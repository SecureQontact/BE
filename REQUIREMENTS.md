# Qontact — Requirements Analysis

**Course:** Secure Software Design (SSD) — Unical
**Project:** Qontact — a *secure personal contacts / address book*
**Killer feature:** share a single contact via a **signed, expiring QR code**

This document is the shared reference for the team. It describes **what** we build and **why**,
and maps every requirement to the professor's grading points so the project scores the full **10/10**.

---

## 1. Goal & scope

Qontact is a secure address book:

- Every user manages **only their own** contacts (personal rubrica).
- A user can **share one contact** with someone else through a QR code that is **signed** and
  **expires** after a short time (secure, time-limited sharing — the "killer feature").
- The system is split into **three sub-projects**, each in its own git repository:
  1. **Backend** — Django REST API (the source of truth).
  2. **TUI front-end** — Python text UI.
  3. **Web front-end** — browser GUI.

Out of scope (keep it small, as the professor asks): groups, messaging, photos, social features.

---

## 2. Scoring map — the 10 points

| # | Professor's requirement | Points | How Qontact delivers it |
|---|---|---|---|
| 1 | Git repos per sub-project + link + short presentation/video | 1 | 3 public repos (below) + final demo |
| 2 | Django REST Framework with CORS and documentation | 1 | DRF + `django-cors-headers` + `drf-spectacular` (Swagger/ReDoc) |
| 3 | At least one model (don't overdo) | 1 | `Contact` model (+ built-in `User`) |
| 4 | Expose models via API, **validate incoming data** | 1 | DRF serializers + **value objects** (always-valid domain) |
| 5 | Authentication and authorization, done properly | 1 | Token auth + roles + **object-level ownership** |
| 6 | Test the backend, coverage **> 90%** | 1 | `pytest` + `pytest-cov` on domain, API, permissions |
| 7 | Python **TUI** front-end | 2 | menu-driven TUI calling the API |
| 8 | Test the TUI, coverage **> 90%** | 1 | `pytest` on the TUI logic |
| 9 | Browser / mobile / desktop front-end | 1 | Web GUI (framework below) |
| | **Total** | **10** | |

---

## 3. Repositories

| Sub-project | Repository | Owner |
|---|---|---|
| Backend (Django REST) | `SSD_Qontact_backend` | _(fill in)_ |
| TUI (Python)          | `SSD_Qontact_TUI`     | _(fill in)_ |
| Web GUI               | `SSD_Qontact_web`     | _(fill in)_ |

> Each repo must be **sent to the professor** as a link, and the result presented (oral or video).

---

## 4. Architecture

```
  TUI (Python)        Web GUI (browser)
        \                 /
         \               /   HTTPS + token
          v             v
      ===========================
      Backend — Django REST API
        - authentication (token)
        - authorization (roles + ownership)
        - validation (serializers + value objects)
      ===========================
                 |
                 v
              Database
```

The **backend is the only source of truth**: both front-ends are thin clients that call the same API.

---

## 5. Domain model & validation (DDD)

### 5.1 `Contact` (the one model)

| Field | Type | Notes |
|---|---|---|
| `owner` | FK → User | who the contact belongs to (security boundary) |
| `first_name` | string | required |
| `last_name` | string | optional |
| `phone` | string | validated (see value object) |
| `email` | string | optional, validated |
| `label` | string | optional (e.g. "family", "work") |
| `created_at` / `updated_at` | datetime | automatic |

### 5.2 Value objects (always-valid domain)

Validation does **not** live only in the serializer: the domain uses immutable, self-validating
value objects (SSD style, same approach as the professor's `dealer` example):

- **`PhoneNumber`** — optional `+` then 7–15 digits.
- **`PersonName`** — letters and single spaces, bounded length.

Rules each value object enforces, **in order**: `not null → type → size/length → value/format`.
An invalid value **can never be constructed** → no invalid data ever reaches the database.

---

## 6. REST API specification

Base path: `/api/v1/`

| Method | Path | Auth | Who can | Body / Result |
|---|---|---|---|---|
| POST | `/auth/register/` | public | anyone | create a user account |
| POST | `/auth/login/` | public | anyone | returns an auth **token** |
| GET | `/contacts/` | token | user → own; staff/admin → all | paginated list |
| POST | `/contacts/` | token | user | create a contact (owned by caller) |
| GET | `/contacts/{id}/` | token | owner / staff / admin | one contact |
| PUT/PATCH | `/contacts/{id}/` | token | owner / admin | update |
| DELETE | `/contacts/{id}/` | token | owner / admin | delete |
| POST | `/contacts/{id}/share-qr/` | token | owner | returns a QR encoding a signed, expiring link |
| GET | `/contacts/shared/{token}/` | token | any logged-in user with a valid token | import that single contact |

Status codes: `200/201` ok, `400` invalid input, `401` not authenticated, `403` not allowed,
`404` not found (also used when the resource exists but is not yours — see IDOR), `410` expired token.

---

## 7. Authentication & Authorization

- **Authentication:** token-based (login returns a token sent on every request).
- **Authorization — two levels:**
  - **Role-based** (Django Groups): `User`, `Staff`, `Admin`.
  - **Object-level** (ownership): a user may touch a contact **only if** `contact.owner == request.user`.

### Governance

| Action | User | Staff | Admin / superuser |
|---|---|---|---|
| Create contact | yes (own) | yes | yes |
| View contacts | **own only** | all (read) | all |
| Edit / delete | **own only** | no | all |
| Manage users / roles | no | no | yes |

---

## 8. Security requirements (SSD focus)

1. **Always-valid objects** — value objects validate at construction; invalid state is impossible.
2. **Input validation order** — not null → type → size → value/format (size before content).
3. **IDOR protection** — requesting a contact that is not yours returns **404** (never leak that it exists).
4. **QR sharing = capability** — the token is **signed** (tamper-proof), **expires** (time-limited),
   and grants access to **one single contact** (least privilege). Reuse Django's `TimestampSigner`.
5. **No secrets in git** — `SECRET_KEY` and any key from environment variables; `.gitignore` excludes
   `.venv`, `db.sqlite3`, `.coverage`, `application-local.*`.
6. **CORS** restricted to the known front-end origins; `DEBUG = False` outside local dev.
7. **Never log** sensitive data (contacts, tokens).

---

## 9. Testing

- Framework: **`pytest`** + **`pytest-cov`**; target **> 90%** coverage on backend and TUI.
- Backend tests must cover:
  - value objects (valid + every invalid case + immutability + equality),
  - API happy paths and error paths (400 / 401 / 403 / 404),
  - **authorization**: a user cannot read/edit another user's contact (IDOR),
  - QR: valid token works, tampered/expired token is rejected.

---

## 10. Front-ends

Both consume the same API; no business logic duplicated client-side.

**TUI (Python) — 3 points (incl. tests):**
- login, then menu: list / add / edit / delete **own** contacts, show a contact's QR.
- logic separated from I/O so it can be tested (> 90%).

**Web GUI — 1 point:**
- framework: _(team choice — e.g. Angular / React / plain JS)_.
- same features as the TUI, through the API.

---

## 11. Definition of Done (per point)

- [ ] 3 repos public, links collected, demo prepared (P1)
- [ ] DRF + CORS + Swagger reachable at `/swagger/` (P2)
- [ ] `Contact` model + migration (P3)
- [ ] CRUD API with validation (serializers + value objects) (P4)
- [ ] token auth + roles + ownership checks (P5)
- [ ] backend coverage > 90% (P6)
- [ ] TUI implemented (P7) and tested > 90% (P8)
- [ ] Web GUI implemented (P9)

---

## 12. Work split (to fill in together)

| Area | Owner |
|---|---|
| Backend: domain + API | |
| Backend: auth + permissions | |
| Backend: QR feature | |
| Backend: tests | |
| TUI + tests | |
| Web GUI | |
| Presentation / video | |
