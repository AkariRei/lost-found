import {api} from "./api.js";
import {language, t} from "./i18n.js";
import {button, node} from "./ui.js";

const $ = (id) => document.getElementById(id);
let requestId = 0;

const activityLabels = {
  users: "moderationUsers",
  recent_items: "moderationRecent",
  pending_reports: "moderationPending",
  hidden_items: "moderationHidden",
};
const reportStatuses = {pending: "pending", dismissed: "reportDismissed", hidden: "reportHidden"};

function reportDate(value) {
  return new Intl.DateTimeFormat(language, {dateStyle: "medium", timeStyle: "short"}).format(new Date(value));
}

function displayStatus(message, retry = false) {
  const status = $("moderation-status");
  status.replaceChildren();
  status.hidden = !message;
  if (!message) return;
  const content = node("div");
  content.append(node("p", message));
  if (retry) content.append(button(t("retry"), "button button-neutral", loadModeration));
  status.append(content);
}

export function clearModeration() {
  requestId++;
  $("moderation-stats").replaceChildren();
  $("moderation-reports").replaceChildren();
  displayStatus("");
}

export async function loadModeration() {
  const request = ++requestId;
  const reports = $("moderation-reports");
  const status = $("moderation-filter").value;
  const query = status ? "?" + new URLSearchParams({status}) : "";
  reports.setAttribute("aria-busy", "true");
  reports.replaceChildren();
  displayStatus(t("loading"));
  try {
    const [activity, queue] = await Promise.all([api("/admin/activity"), api("/admin/reports" + query)]);
    if (request !== requestId) return;
    const number = new Intl.NumberFormat(language);
    $("moderation-stats").replaceChildren(...Object.entries(activityLabels).map(([key, label]) => {
      const stat = node("div", undefined, "moderation-stat");
      stat.append(node("dt", t(label)), node("dd", number.format(activity[key])));
      return stat;
    }));
    reports.append(...queue.map(reportCard));
    displayStatus(queue.length ? "" : t("noReports"));
  } catch (error) {
    if (request === requestId) {
      $("moderation-stats").replaceChildren();
      displayStatus(error.message, true);
    }
  } finally {
    if (request === requestId) reports.setAttribute("aria-busy", "false");
  }
}

function reportCard(report) {
  const card = node("article", undefined, "moderation-card");
  const heading = node("div", undefined, "claim-heading");
  heading.append(
    node("h3", report.item_title ?? t("reportedListingRemoved")),
    node("span", t(reportStatuses[report.status]), "badge badge-" + (report.status === "hidden" ? "returned" : "found")),
  );
  card.append(heading, node("p", t("reportReason." + report.reason) + " · " + reportDate(report.created_at), "card-meta"));
  if (report.details) card.append(node("p", report.details, "claim-message"));
  if (report.item_description) {
    const listing = node("details");
    listing.append(node("summary", t("itemDetails")), node("p", report.item_description, "claim-message"));
    card.append(listing);
  }
  if (report.reviewed_at) card.append(node("p", t("reviewedAt") + " · " + reportDate(report.reviewed_at), "card-meta"));
  if (report.status === "pending") addActions(card, report);
  return card;
}

function addActions(card, report) {
  const actions = node("div", undefined, "modal-actions");
  const errorBox = node("p", undefined, "form-error");
  errorBox.setAttribute("role", "alert");
  errorBox.hidden = true;
  const decide = async (decision) => {
    if (decision === "hide" && !window.confirm(t("confirmReportHide"))) return;
    const request = requestId;
    const controls = actions.querySelectorAll("button");
    controls.forEach((control) => { control.disabled = true; });
    errorBox.hidden = true;
    try {
      await api("/admin/reports/" + report.id, {method: "PATCH", body: {decision}});
      if (request === requestId) {
        document.dispatchEvent(new CustomEvent("campus-report-reviewed", {
          detail: t(decision === "hide" ? "reportHidden" : "reportDismissed"),
        }));
        await loadModeration();
      }
    } catch (error) {
      errorBox.textContent = error.message;
      errorBox.hidden = false;
    } finally {
      controls.forEach((control) => { control.disabled = false; });
    }
  };
  actions.append(button(t("reportDismiss"), "button button-neutral", () => decide("dismiss")));
  if (report.item_id !== null) actions.append(button(t("reportHide"), "button button-danger", () => decide("hide")));
  card.append(errorBox, actions);
}
