import {api, getToken, setToken, validationMessage} from "./api.js";
import {countLabel, faqEntries, language, localized, readPreference, savePreference, setLanguage, t, translatePage} from "./i18n.js";
import {clearModeration, loadModeration} from "./moderation.js";
import {button, card, categories, claimBadge, icon, locations, metadata, node, options, tags} from "./ui.js";

const $ = (id) => document.getElementById(id);
const pageSize = 9;
const views = {
  "#home": "home",
  "#announcements": "catalog",
  "#account": "account",
  "#my-claims": "account",
  "#moderation": "moderation",
  "#help": "help",
};
let user = null;
let checkingSession = Boolean(getToken());
let board = "catalog";
let kind = "";
let page = 0;
let listingRequest = 0;
let latestRequest = 0;
let detailRequest = 0;
let searchTimer;
let toastTimer;
let editId = null;
let deleteId = null;
let reportItemId = null;
let registering = false;
let afterLogin = null;

function toast(text) {
  $("toast").textContent = text;
  $("toast").hidden = false;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => { $("toast").hidden = true; }, 4200);
}

function formError(element, message = "") {
  element.textContent = message;
  element.hidden = !message;
}

function showDialog(dialog) {
  for (const open of document.querySelectorAll("dialog[open]")) {
    if (open !== dialog) open.close();
  }
  if (!dialog.open) dialog.showModal();
}

function renderSession() {
  const admin = user?.role === "admin";
  $("sign-in").hidden = checkingSession || Boolean(user);
  $("sign-out").hidden = !user;
  $("account-loading").hidden = !checkingSession;
  $("account-guest").hidden = checkingSession || Boolean(user);
  $("account-profile").hidden = !user;
  $("account-name").textContent = user?.name ?? "";
  $("account-email").textContent = user?.email ?? "";
  $("account-avatar").textContent = Array.from(user?.name.trim() ?? "")[0]?.toLocaleUpperCase(language) ?? "";
  $("moderation-link").hidden = !admin;
  $("moderation-loading").hidden = !checkingSession;
  $("moderation-locked").hidden = checkingSession || admin;
  $("moderation-sign-in").hidden = Boolean(user);
  $("moderation-content").hidden = !admin;
  const accessMessage = $("moderation-access-message");
  accessMessage.dataset.i18n = user ? "error.admin_required" : "moderationSignIn";
  accessMessage.textContent = t(accessMessage.dataset.i18n);
}

function currentView() {
  return views[window.location.hash] ?? "home";
}

function markCurrent(link, active) {
  if (active) link.setAttribute("aria-current", "page");
  else link.removeAttribute("aria-current");
}

function renderRoute() {
  clearTimeout(searchTimer);
  if (window.location.hash === "#dropoff") history.replaceState(history.state, "", "#home");
  const view = currentView();
  const inAccount = view === "account";
  const showBoard = view === "catalog" || (inAccount && Boolean(user));
  $("home").hidden = view !== "home";
  $("account").hidden = !inAccount;
  $("announcements").hidden = !showBoard;
  $("help").hidden = view !== "help";
  $("moderation").hidden = view !== "moderation";
  if (view !== "moderation" || user?.role !== "admin") clearModeration();
  document.querySelectorAll(".main-nav [data-view]").forEach((link) => markCurrent(link, link.dataset.view === view));

  if (showBoard) {
    const nextBoard = window.location.hash === "#my-claims" ? "claims" : "mine";
    selectBoard(inAccount ? nextBoard : "catalog");
  } else {
    listingRequest++;
    void refreshListings();
  }
}

const boardCopy = {
  catalog: "catalogHint",
  mine: "mineHint",
  claims: "claimsHint",
};

function selectBoard(nextBoard) {
  if (nextBoard !== "catalog" && !user) return;
  if (board !== nextBoard) {
    board = nextBoard;
    $("filters").reset();
    setKind("");
  }
  page = 0;
  renderBoard();
  void loadBoard();
}

function renderBoard() {
  $("board-title").textContent = t(board);
  $("board-description").textContent = t(boardCopy[board]);
  $("catalog-controls").hidden = board === "claims";
  document.querySelectorAll("[data-account-board]").forEach((link) => {
    markCurrent(link, link.dataset.accountBoard === board);
  });
}

function setKind(value) {
  kind = value;
  document.querySelectorAll("[data-kind]").forEach((tab) => {
    tab.setAttribute("aria-pressed", String(tab.dataset.kind === kind));
  });
}

function listingState(status, message, reload) {
  status.hidden = !message;
  status.replaceChildren();
  if (!message) return;
  const content = node("div");
  content.append(node("p", message));
  if (reload) content.append(button(t("retry"), "button button-neutral", reload));
  status.append(content);
}

async function loadLatest() {
  const request = ++latestRequest;
  const grid = $("latest-grid");
  const status = $("latest-status");
  grid.setAttribute("aria-busy", "true");
  grid.replaceChildren();
  listingState(status, t("loading"));
  try {
    const {items} = await api("/items?status=open&limit=3", {auth: false});
    if (request !== latestRequest) return;
    listingState(status, items.length ? "" : t("noRecentListings"));
    grid.append(...items.map((item) => card(item, openDetails)));
  } catch (error) {
    if (request === latestRequest) listingState(status, error.message, loadLatest);
  } finally {
    if (request === latestRequest) grid.setAttribute("aria-busy", "false");
  }
}

function refreshListings() {
  if (!$("announcements").hidden) return loadBoard();
  if (currentView() === "home") return loadLatest();
  if (currentView() === "moderation" && user?.role === "admin") return loadModeration();
}

async function loadBoard() {
  const request = ++listingRequest;
  const grid = $("card-grid");
  const status = $("board-status");
  grid.setAttribute("aria-busy", "true");
  $("result-count").textContent = "";
  $("pages").hidden = true;
  grid.replaceChildren();
  listingState(status, t("loading"));

  try {
    if (board === "claims") {
      const claims = await api("/claims/mine");
      if (request !== listingRequest) return;
      $("result-count").textContent = countLabel("claims", claims.length);
      listingState(status, claims.length ? "" : t("noClaims"));
      if (claims.length) {
        const list = node("div", undefined, "claim-grid");
        list.append(...claims.map(sentClaim));
        grid.append(list);
      }
      return;
    }

    const params = new URLSearchParams({skip: page * pageSize, limit: pageSize});
    for (const [key, value] of new FormData($("filters"))) {
      if (value.trim()) params.set(key, value.trim());
    }
    if (kind) params.set("kind", kind);
    const filtered = ["q", "category", "location", "kind"].some((key) => params.has(key));
    if (board === "mine") params.set("mine", "true");
    const data = await api("/items?" + params, {auth: board === "mine"});
    if (request !== listingRequest) return;
    if (!data.items.length && page > 0) {
      page = Math.max(0, Math.ceil(data.total / pageSize) - 1);
      void loadBoard();
      return;
    }
    $("result-count").textContent = countLabel("listings", data.total);
    const emptyMessage = board === "mine" && !filtered ? "noMyListings" : "noListings";
    listingState(status, data.items.length ? "" : t(emptyMessage));
    grid.append(...data.items.map((item) => card(item, openDetails)));
    $("pages").hidden = data.total <= pageSize;
    $("page-number").textContent = (page + 1) + " / " + Math.ceil(data.total / pageSize);
    $("previous").disabled = page === 0;
    $("next").disabled = (page + 1) * pageSize >= data.total;
  } catch (error) {
    if (request === listingRequest) listingState(status, error.message, loadBoard);
  } finally {
    if (request === listingRequest) grid.setAttribute("aria-busy", "false");
  }
}

function sentClaim(claim) {
  const entry = node("article", undefined, "claim-entry");
  const heading = node("div", undefined, "claim-heading");
  heading.append(button(claim.item_title, "card-link", () => openDetails(claim.item_id)), claimBadge(claim.status));
  entry.append(heading, node("p", claim.message, "claim-message"));
  return entry;
}

function openAuth(callback = null) {
  afterLogin = callback;
  $("auth-form").reset();
  setAuthMode(false);
  showDialog($("auth-dialog"));
}

function setAuthMode(signUp) {
  registering = signUp;
  const form = $("auth-form");
  $("name-field").hidden = !signUp;
  form.elements.namedItem("name").required = signUp;
  form.elements.password.minLength = signUp ? 8 : 1;
  form.elements.password.autocomplete = signUp ? "new-password" : "current-password";
  $("auth-title").textContent = t(signUp ? "signUpTitle" : "signInTitle");
  $("auth-submit").textContent = t(signUp ? "signUp" : "signIn");
  $("auth-question").textContent = t(signUp ? "accountExists" : "accountMissing");
  $("auth-switch").textContent = t(signUp ? "signIn" : "signUp");
  formError($("auth-error"));
}

async function submitAuth(event) {
  event.preventDefault();
  const submit = $("auth-submit");
  const data = Object.fromEntries(new FormData(event.currentTarget));
  const {email, password} = data;
  submit.disabled = true;
  $("auth-switch").disabled = true;
  formError($("auth-error"));
  try {
    if (registering) {
      await api("/auth/register", {method: "POST", body: data, auth: false});
      setAuthMode(false);
    }
    const result = await api("/auth/login", {method: "POST", body: {email, password}, auth: false});
    const callback = afterLogin;
    afterLogin = null;
    setToken(result.access_token);
    user = result.user;
    renderSession();
    $("auth-dialog").close();
    if (["account", "moderation"].includes(currentView())) renderRoute();
    toast(t("signedIn"));
    if (callback) await callback();
  } catch (error) {
    formError($("auth-error"), error.message);
  } finally {
    submit.disabled = false;
    $("auth-switch").disabled = false;
  }
}

function signOut(expired = false) {
  setToken(null);
  user = null;
  checkingSession = false;
  renderSession();
  if ($("detail-dialog").open) $("detail-dialog").close();
  if ($("edit-dialog").open) $("edit-dialog").close();
  if ($("delete-dialog").open) $("delete-dialog").close();
  if ($("report-dialog").open) $("report-dialog").close();
  if (board !== "catalog") $("card-grid").replaceChildren();
  if (["account", "moderation"].includes(currentView())) renderRoute();
  toast(t(expired ? "sessionExpired" : "signedOut"));
}

function localDay() {
  const now = new Date();
  const local = new Date(now.getTime() - now.getTimezoneOffset() * 60000);
  return local.toISOString().slice(0, 10);
}

function openEditor(item = null) {
  if (!user) {
    openAuth(() => openEditor(item));
    return;
  }
  const form = $("edit-form");
  form.reset();
  editId = item?.id ?? null;
  $("edit-title").textContent = t(item ? "editListing" : "newListing");
  $("edit-submit").textContent = t(item ? "save" : "publish");
  form.elements.event_date.value = localDay();
  if (item) {
    for (const key of ["title", "description", "category", "location", "event_date", "kind"]) {
      form.elements.namedItem(key).value = item[key];
    }
  }
  formError($("edit-error"));
  showDialog($("edit-dialog"));
}

async function submitItem(event) {
  event.preventDefault();
  const submit = $("edit-submit");
  const id = editId;
  const body = Object.fromEntries(new FormData(event.currentTarget));
  submit.disabled = true;
  formError($("edit-error"));
  try {
    await api(id ? "/items/" + id : "/items", {method: id ? "PUT" : "POST", body});
    $("edit-dialog").close();
    toast(t(id ? "listingSaved" : "listingPosted"));
    if (id) {
      void refreshListings();
      await openDetails(id);
    } else {
      $("filters").reset();
      setKind("");
      const destination = currentView() === "account" ? "#account" : "#announcements";
      if (window.location.hash === destination) renderRoute();
      else window.location.hash = destination;
    }
  } catch (error) {
    formError($("edit-error"), error.message);
  } finally {
    submit.disabled = false;
  }
}

function openDelete(itemId) {
  deleteId = itemId;
  formError($("delete-error"));
  showDialog($("delete-dialog"));
  $("delete-cancel").focus();
}

async function deleteItem() {
  const id = deleteId;
  $("delete-confirm").disabled = true;
  formError($("delete-error"));
  try {
    await api("/items/" + id, {method: "DELETE"});
    $("delete-dialog").close();
    toast(t("listingDeleted"));
    await refreshListings();
  } catch (error) {
    formError($("delete-error"), error.message);
  } finally {
    $("delete-confirm").disabled = false;
  }
}

function openReport(item) {
  if (!user) {
    openAuth(() => openReport(item));
    return;
  }
  reportItemId = item.id;
  $("report-form").reset();
  $("report-item-title").textContent = item.title;
  formError($("report-error"));
  showDialog($("report-dialog"));
}

async function submitReport(event) {
  event.preventDefault();
  const itemId = reportItemId;
  const submit = $("report-submit");
  const data = Object.fromEntries(new FormData(event.currentTarget));
  submit.disabled = true;
  formError($("report-error"));
  try {
    await api("/items/" + itemId + "/reports", {method: "POST", body: data});
    if ($("report-dialog").open && reportItemId === itemId) {
      $("report-dialog").close();
      toast(t("reportSent"));
      await openDetails(itemId);
    }
  } catch (error) {
    if ($("report-dialog").open && reportItemId === itemId) formError($("report-error"), error.message);
  } finally {
    submit.disabled = false;
  }
}

async function openDetails(id) {
  const dialog = $("detail-dialog");
  const content = $("detail-content");
  const request = ++detailRequest;
  $("detail-title").textContent = t("itemDetails");
  content.replaceChildren(node("p", t("loading"), "modal-hint"));
  showDialog(dialog);
  try {
    const item = await api("/items/" + id, {auth: false});
    if (request !== detailRequest || !dialog.open) return;
    $("detail-title").textContent = item.title;
    content.replaceChildren(
      tags(item),
      metadata(item, "detail-meta card-meta"),
      node("p", item.description, "detail-description"),
    );
    content.append(button(t("reportListing"), "button button-neutral detail-report", () => openReport(item)));
    content.append(node("hr", undefined, "detail-divider"));

    if (item.author_id === user?.id) {
      await renderIncoming(item, content, request);
      return;
    }
    if (item.status === "returned") {
      content.append(node("p", t("claimClosed"), "modal-hint"));
    } else if (user) {
      const claims = await api("/claims/mine");
      if (request !== detailRequest || !dialog.open) return;
      const pending = claims.find((claim) => claim.item_id === id && claim.status === "pending");
      content.append(pending ? node("p", t("claimPending"), "modal-hint") : claimForm(id));
    } else {
      content.append(button(t("signInToClaim"), "button button-forest", () => openAuth(() => openDetails(id))));
    }
  } catch (error) {
    if (request !== detailRequest || !dialog.open) return;
    content.append(node("p", error.message, "form-error"));
    content.querySelector(".modal-hint")?.remove();
  }
}

async function renderIncoming(item, content, request) {
  const actions = node("div", undefined, "modal-actions");
  actions.append(
    button(t("delete"), "button button-neutral", () => openDelete(item.id)),
    button(t("edit"), "button button-forest", () => openEditor(item)),
  );
  content.append(actions, node("h3", t("incomingClaims"), "detail-section-title"));
  const status = node("p", t("loadingClaims"), "modal-hint");
  content.append(status);
  let claims;
  try {
    claims = await api("/items/" + item.id + "/claims");
  } finally {
    status.remove();
  }
  if (request !== detailRequest || !$("detail-dialog").open) return;
  if (!claims.length) content.append(node("p", t("noIncomingClaims"), "modal-hint"));
  content.append(...claims.map((claim) => incomingClaim(item, claim)));
}

function claimForm(id) {
  const form = node("form");
  const label = node("label", t("describeItem"));
  const message = node("textarea");
  message.required = true;
  message.minLength = 10;
  message.maxLength = 1000;
  message.rows = 3;
  message.placeholder = t("claimPlaceholder");
  label.append(message);
  const errorBox = node("p", undefined, "form-error");
  errorBox.setAttribute("role", "alert");
  errorBox.hidden = true;
  const submit = node("button", t("sendClaim"), "button button-forest");
  submit.type = "submit";
  form.append(label, errorBox, submit);
  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    submit.disabled = true;
    formError(errorBox);
    try {
      await api("/items/" + id + "/claims", {method: "POST", body: {message: message.value}});
      toast(t("claimSent"));
      await openDetails(id);
    } catch (error) {
      formError(errorBox, error.message);
    } finally {
      submit.disabled = false;
    }
  });
  return form;
}

function incomingClaim(item, claim) {
  const entry = node("article", undefined, "claim-entry");
  const heading = node("div", undefined, "claim-heading");
  heading.append(node("strong", claim.requester_name), claimBadge(claim.status));
  entry.append(heading, node("p", claim.message, "claim-message"));
  if (claim.status !== "pending" || item.status !== "open") return entry;

  const errorBox = node("p", undefined, "form-error");
  errorBox.setAttribute("role", "alert");
  errorBox.hidden = true;
  const actions = node("div", undefined, "modal-actions");
  const decide = async (decision) => {
    const controls = $("detail-content").querySelectorAll("[data-decision]");
    controls.forEach((control) => { control.disabled = true; });
    formError(errorBox);
    try {
      await api("/items/" + item.id + "/claims/" + claim.id, {method: "PATCH", body: {decision}});
      toast(t(decision === "accept" ? "claimAccepted" : "claimRejected"));
      void refreshListings();
      await openDetails(item.id);
    } catch (error) {
      formError(errorBox, error.message);
    } finally {
      controls.forEach((control) => { control.disabled = false; });
    }
  };
  const reject = button(t("reject"), "button button-neutral", () => decide("reject"));
  const accept = button(t("accept"), "button button-forest", () => decide("accept"));
  reject.dataset.decision = "reject";
  accept.dataset.decision = "accept";
  actions.append(reject, accept);
  entry.append(errorBox, actions);
  return entry;
}

function applyFilters() {
  clearTimeout(searchTimer);
  page = 0;
  void loadBoard();
}

function renderLanguage(value) {
  setLanguage(value);
  $("language-select").value = language;
  translatePage();
  faqEntries.forEach(([question, answer], index) => {
    const details = $("questions").children[index];
    details.firstElementChild.textContent = localized(question);
    details.lastElementChild.textContent = localized(answer);
  });
  $("theme-toggle").title = t("theme");
  renderBoard();
}

function renderTheme(dark) {
  document.documentElement.dataset.theme = dark ? "dark" : "light";
  document.querySelector('meta[name="theme-color"]').content = dark ? "#191f1d" : "#ffffff";
  const control = $("theme-toggle");
  control.setAttribute("aria-pressed", String(dark));
  control.replaceChildren(icon(dark ? "sun" : "moon"));
}

function localizeInvalidField(event) {
  const field = event.target;
  if (!field.closest("dialog")) return;
  const validity = field.validity;
  let message = validationMessage("invalid");
  if (validity.valueMissing) message = validationMessage("missing");
  else if (validity.typeMismatch && field.type === "email") message = validationMessage("email");
  else if (validity.tooShort) message = validationMessage("string_too_short", field.minLength);
  else if (validity.tooLong) message = validationMessage("string_too_long", field.maxLength);
  field.setCustomValidity(message);
}

function setup() {
  document.querySelectorAll("[data-icon]").forEach((holder) => holder.replaceChildren(icon(holder.dataset.icon)));
  options($("filter-category"), "category", categories);
  options($("filter-location"), "location", locations);
  options($("edit-form").elements.category, "category", categories);
  options($("edit-form").elements.location, "location", locations);
  faqEntries.forEach((_, index) => {
    const details = node("details");
    details.open = index === 0;
    details.append(node("summary"), node("p"));
    $("questions").append(details);
  });
  $("language-select").addEventListener("change", (event) => {
    clearTimeout(searchTimer);
    savePreference("language", event.target.value);
    renderLanguage(event.target.value);
    $("toast").hidden = true;
    void refreshListings();
  });
  $("theme-toggle").addEventListener("click", () => {
    const dark = document.documentElement.dataset.theme !== "dark";
    savePreference("theme", dark ? "dark" : "light");
    renderTheme(dark);
  });
  document.addEventListener("invalid", localizeInvalidField, true);
  for (const eventName of ["input", "change"]) {
    document.addEventListener(eventName, (event) => event.target.setCustomValidity?.(""));
  }
  document.addEventListener("reset", (event) => {
    for (const field of event.target.elements) field.setCustomValidity?.("");
  });

  document.querySelectorAll("[data-close]").forEach((control) => {
    control.addEventListener("click", () => control.closest("dialog").close());
  });
  document.querySelectorAll("[data-new]").forEach((control) => {
    control.addEventListener("click", () => openEditor());
  });
  window.addEventListener("hashchange", () => {
    renderRoute();
    window.scrollTo(0, 0);
  });
  document.querySelectorAll("[data-kind]").forEach((tab) => {
    tab.addEventListener("click", () => {
      setKind(tab.dataset.kind);
      applyFilters();
    });
  });
  $("filters").addEventListener("submit", (event) => {
    event.preventDefault();
    applyFilters();
  });
  $("filter-search").addEventListener("input", () => {
    clearTimeout(searchTimer);
    searchTimer = setTimeout(applyFilters, 250);
  });
  $("filter-category").addEventListener("change", applyFilters);
  $("filter-location").addEventListener("change", applyFilters);
  $("previous").addEventListener("click", () => { page--; void loadBoard(); });
  $("next").addEventListener("click", () => { page++; void loadBoard(); });
  $("auth-switch").addEventListener("click", () => setAuthMode(!registering));
  $("sign-in").addEventListener("click", () => openAuth());
  $("account-sign-in").addEventListener("click", () => openAuth());
  $("moderation-sign-in").addEventListener("click", () => openAuth());
  $("moderation-filter").addEventListener("change", loadModeration);
  document.addEventListener("campus-report-reviewed", (event) => toast(event.detail));
  $("sign-out").addEventListener("click", () => signOut());
  $("auth-form").addEventListener("submit", submitAuth);
  $("edit-form").addEventListener("submit", submitItem);
  $("report-form").addEventListener("submit", submitReport);
  $("delete-confirm").addEventListener("click", deleteItem);
  $("delete-cancel").addEventListener("click", () => openDetails(deleteId));
  window.addEventListener("campus-session-expired", () => signOut(true));
}

setup();
renderLanguage(readPreference("language"));
renderTheme(readPreference("theme") === "dark");
renderSession();
renderRoute();
if (checkingSession) {
  api("/auth/me").then((account) => {
    user = account;
  }).catch((error) => {
    if (error.status !== 401) toast(error.message);
  }).finally(() => {
    checkingSession = false;
    renderSession();
    if (["account", "moderation"].includes(currentView())) renderRoute();
  });
}
