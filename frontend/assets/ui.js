import {language, t} from "./i18n.js";

const paths = {
  pin: '<path d="M20 10c0 5-8 10-8 10s-8-5-8-10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.5"/>',
  search: '<circle cx="10.8" cy="10.8" r="6.2"/><path d="m16 16 4 4"/>',
  plus: '<path d="M12 5v14M5 12h14"/>',
  chevron: '<path d="m6 9 6 6 6-6"/>',
  close: '<path d="m6 6 12 12M6 18 18 6"/>',
  profile: '<circle cx="12" cy="8" r="3.5"/><path d="M5 20v-2a7 7 0 0 1 14 0v2"/>',
  list: '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6m-6 4h6m-6 4h4"/>',
  message: '<path d="M4 5h16v11H9l-5 4V5Z" stroke-linejoin="round"/><path d="M8 9h8m-8 3h5"/>',
  calendar: '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M7 3v4m10-4v4M3 10h18"/>',
  electronics: '<path d="M4 14v-3a8 8 0 0 1 16 0v3"/><rect x="4" y="12" width="5" height="8" rx="2"/><rect x="15" y="12" width="5" height="8" rx="2"/>',
  keys: '<circle cx="8" cy="8" r="4"/><path d="m11 11 9 9m-4-4 2-2m0 4 2-2"/>',
  documents: '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="8" cy="11" r="1.5"/><path d="M6 15h4m4-5h4m-4 4h4"/>',
  accessories: '<path d="M6 8h12l2 13H4L6 8Z"/><path d="M9 9V6a3 3 0 0 1 6 0v3"/>',
  clothing: '<path d="m8 4-5 3 2 5 3-1v9h8v-9l3 1 2-5-5-3a4 4 0 0 1-8 0Z"/>',
  other: '<rect x="4" y="5" width="16" height="14" rx="2"/><path d="M4 10h16m-10 5h4"/>',
  moon: '<path d="M21 13.3A8.8 8.8 0 0 1 10.7 3 9 9 0 1 0 21 13.3Z"/>',
  sun: '<circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M5 19l1.5-1.5m11-11L19 5"/>',
};

export const categories = ["electronics", "keys", "documents", "accessories", "clothing", "other"];
export const locations = ["library", "main", "cafeteria", "sports", "dorm", "other"];

export function node(tag, text, className) {
  const element = document.createElement(tag);
  if (text !== undefined) element.textContent = text;
  if (className) element.className = className;
  return element;
}

export function icon(name) {
  const element = node("span");
  element.setAttribute("aria-hidden", "true");
  if (Object.hasOwn(paths, name)) {
    element.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">' + paths[name] + '</svg>';
  }
  return element;
}

export function button(text, className, action) {
  const element = node("button", text, className);
  element.type = "button";
  element.addEventListener("click", action);
  return element;
}

export function tags(item) {
  const list = node("div", undefined, "item-tags");
  list.append(node("span", t(item.kind), "badge badge-" + item.kind));
  if (item.status === "returned") list.append(node("span", t("returned"), "badge badge-returned"));
  return list;
}

export function claimBadge(status) {
  return node("span", t(status), "badge badge-" + status);
}

const months = [
  "қаңтар", "ақпан", "наурыз", "сәуір", "мамыр", "маусым",
  "шілде", "тамыз", "қыркүйек", "қазан", "қараша", "желтоқсан",
];

export function dateLabel(date) {
  const [year, month, day] = date.split("-").map(Number);
  const includeYear = year !== new Date().getFullYear();
  if (language !== "kk") {
    return new Intl.DateTimeFormat(language, {
      day: "numeric", month: "long", year: includeYear ? "numeric" : undefined, timeZone: "UTC",
    }).format(new Date(date));
  }
  const label = day + " " + months[month - 1];
  return includeYear ? label + " " + year : label;
}

export function metadata(item, className = "card-meta") {
  const box = node("div", undefined, className);
  const place = node("span");
  place.append(icon("pin"), document.createTextNode(t("location." + item.location)));
  const when = node("span");
  when.append(icon("calendar"), document.createTextNode(dateLabel(item.event_date)));
  box.append(place, when);
  return box;
}

const imageClasses = {headphones: "photo-headphones", keys: "photo-keys", backpack: "photo-backpack"};

export function card(item, open) {
  const article = node("article", undefined, "item-card");
  const visual = node("div", undefined, "item-visual");
  visual.dataset.category = item.category;
  const categoryIcon = node("span", undefined, "category-icon");
  categoryIcon.append(icon(item.category));
  visual.append(categoryIcon);
  if (Object.hasOwn(imageClasses, item.image_key)) {
    const image = node("img", undefined, imageClasses[item.image_key]);
    image.src = "/assets/campus-hero.webp";
    image.alt = "";
    image.loading = "lazy";
    image.addEventListener("error", () => image.remove(), {once: true});
    visual.append(image);
  }
  visual.append(tags(item));

  const body = node("div", undefined, "card-body");
  const title = node("h3", item.title, "card-title");
  const action = button(t("details"), "card-link card-action", () => open(item.id));
  action.setAttribute("aria-label", t("details") + ": " + item.title);
  body.append(node("p", t("category." + item.category), "card-category"), title, metadata(item), action);
  article.append(visual, body);
  return article;
}

export function options(select, group, values) {
  for (const value of values) {
    const option = node("option");
    option.value = value;
    option.dataset.i18n = group + "." + value;
    select.append(option);
  }
}
