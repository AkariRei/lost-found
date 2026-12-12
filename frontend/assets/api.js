import {t} from "./i18n.js";

const storageKey = "campus-lost-and-found.jwt";

export class ApiError extends Error {
  constructor(message, status) {
    super(message);
    this.status = status;
  }
}

export function getToken() {
  return sessionStorage.getItem(storageKey);
}

export function setToken(token) {
  if (token) sessionStorage.setItem(storageKey, token);
  else sessionStorage.removeItem(storageKey);
}

const labels = {
  name: "name", email: "email", password: "password", title: "title",
  category: "category", event_date: "eventDate", location: "location",
  description: "description", message: "message", kind: "type",
  reason: "reportReason", details: "reportDetails",
};

export function validationMessage(type, limit) {
  if (type === "missing") return t("error.required");
  if (type === "email") return t("error.email_format");
  if (type === "string_too_short" && limit !== undefined) return t("error.short", {limit});
  if (type === "string_too_long" && limit !== undefined) return t("error.long", {limit});
  return t("error.invalid_field");
}

function errorMessage(payload) {
  const {code, detail} = payload ?? {};
  if (code) {
    const translation = t("error." + code);
    if (translation) return translation;
  }
  if (Array.isArray(detail) && detail.length) {
    const issue = detail[0];
    const field = issue.loc?.at(-1);
    const fieldName = t(labels[field] || "error.field");
    const type = field === "email" && issue.type === "value_error" ? "email" : issue.type;
    return fieldName + ": " + validationMessage(type, issue.ctx?.min_length ?? issue.ctx?.max_length);
  }
  return t("error.generic");
}

export async function api(path, {method = "GET", body, auth = true} = {}) {
  const headers = new Headers({Accept: "application/json"});
  const token = auth && getToken();
  if (token) headers.set("Authorization", "Bearer " + token);
  if (body !== undefined) headers.set("Content-Type", "application/json");

  let response;
  try {
    response = await fetch("/api" + path, {
      method,
      headers,
      body: body === undefined ? undefined : JSON.stringify(body),
    });
  } catch {
    throw new ApiError(t("error.network"), 0);
  }
  if (response.status === 204) return undefined;
  const payload = await response.json().catch(() => null);
  if (!response.ok) {
    if (response.status === 401 && token && token === getToken()) {
      setToken(null);
      window.dispatchEvent(new Event("campus-session-expired"));
    }
    throw new ApiError(errorMessage(payload), response.status);
  }
  return payload;
}
