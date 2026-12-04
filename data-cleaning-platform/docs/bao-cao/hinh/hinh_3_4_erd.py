# -*- coding: utf-8 -*-
"""Hình 3.4 - ERD 16 bảng, dựng từ backend/app/models. Chạy: python hinh_3_4_erd.py -> hinh_3_4_erd.png
Chân quạ ở bảng chứa khóa ngoại (phía nhiều), thanh ngang ở bảng được tham chiếu (phía một)."""
from hinh_style import *  # noqa

TW, RH, TH = 3.45, 0.33, 0.42
XA, XB, XC = 1.25, 7.0, 12.75
W = 16.4
P, F, N = "PK", "FK", ""
SPEC = {
    "users": ("A", False, [(P, "id"), (N, "email"), (N, "full_name"), (N, "role"), (N, "is_active"), (N, "password_changed_at"), (N, "…")]),
    "projects": ("A", False, [(P, "id"), (N, "name"), (F, "owner_id"), (N, "created_at"), (N, "…")]),
    "project_members": ("A", True, [(P, "id"), (F, "project_id"), (F, "user_id"), (N, "role")]),
    "audit_logs": ("A", False, [(P, "id"), (F, "user_id"), (F, "project_id"), (N, "entity_type"), (N, "action"), (N, "ip_address"), (N, "…")]),
    "jobs": ("A", True, [(P, "id"), (N, "job_type"), (F, "dataset_id"), (F, "version_id"), (N, "status"), (F, "created_by"), (N, "…")]),
    "ai_requests": ("A", False, [(P, "id"), (F, "user_id"), (F, "job_id"), (N, "provider"), (N, "model"), (N, "purpose"), (N, "status"), (N, "…")]),
    "datasets": ("B", False, [(P, "id"), (F, "project_id"), (N, "name"), (N, "original_filename"), (N, "file_type"), (F, "current_version_id"), (F, "uploaded_by"), (N, "…")]),
    "dataset_versions": ("B", False, [(P, "id"), (F, "dataset_id"), (N, "version_number"), (F, "parent_version_id"), (N, "storage_path"), (N, "row_count"), (F, "created_by"), (N, "…")]),
    "exports": ("B", False, [(P, "id"), (F, "version_id"), (N, "format"), (N, "file_size"), (F, "exported_by"), (N, "…")]),
    "quality_reports": ("B", False, [(P, "id"), (F, "version_id"), (N, "overall_score"), (N, "completeness"), (N, "uniqueness"), (N, "validity"), (N, "consistency"), (N, "…")]),
    "schema_profiles": ("B", False, [(P, "id"), (F, "version_id"), (N, "column_name"), (N, "inferred_type"), (N, "null_ratio"), (N, "unique_ratio"), (N, "…")]),
    "rules": ("C", False, [(P, "id"), (F, "project_id"), (N, "name"), (N, "rule_type"), (N, "params"), (F, "created_by"), (N, "…")]),
    "column_mappings": ("C", True, [(P, "id"), (F, "project_id"), (N, "source_name"), (N, "standard_name"), (N, "…")]),
    "data_issues": ("C", False, [(P, "id"), (F, "version_id"), (N, "column_name"), (N, "issue_type"), (N, "severity"), (N, "affected_count"), (N, "status"), (N, "…")]),
    "suggestions": ("C", False, [(P, "id"), (F, "version_id"), (F, "issue_id"), (N, "source"), (N, "status"), (F, "reviewed_by"), (N, "confidence"), (N, "…")]),
    "cleaning_operations": ("C", False, [(P, "id"), (F, "from_version_id"), (F, "to_version_id"), (F, "rule_id"), (F, "suggestion_id"), (F, "applied_by"), (N, "operation_type"), (N, "…")]),
}
ORDER = {
    "A": ["users", "projects", "project_members", "audit_logs", "jobs", "ai_requests"],
    "B": ["datasets", "dataset_versions", "exports", "quality_reports", "schema_profiles"],
    "C": ["rules", "column_mappings", "data_issues", "suggestions", "cleaning_operations"],
}
COLX = {"A": XA, "B": XB, "C": XC}
# (bảng con, cột FK, bảng cha): đúng toàn bộ 32 khóa ngoại trong backend/app/models
REL = [
    ("projects", "owner_id", "users"), ("project_members", "project_id", "projects"), ("project_members", "user_id", "users"),
    ("audit_logs", "user_id", "users"), ("audit_logs", "project_id", "projects"),
    ("jobs", "created_by", "users"), ("ai_requests", "user_id", "users"), ("ai_requests", "job_id", "jobs"),
    ("jobs", "dataset_id", "datasets"), ("jobs", "version_id", "dataset_versions"),
    ("datasets", "project_id", "projects"), ("datasets", "uploaded_by", "users"),
    ("dataset_versions", "created_by", "users"), ("exports", "exported_by", "users"),
    ("datasets", "current_version_id", "dataset_versions"), ("dataset_versions", "dataset_id", "datasets"),
    ("dataset_versions", "parent_version_id", "dataset_versions"), ("exports", "version_id", "dataset_versions"),
    ("quality_reports", "version_id", "dataset_versions"), ("schema_profiles", "version_id", "dataset_versions"),
    ("data_issues", "version_id", "dataset_versions"), ("suggestions", "version_id", "dataset_versions"),
    ("cleaning_operations", "from_version_id", "dataset_versions"), ("cleaning_operations", "to_version_id", "dataset_versions"),
    ("suggestions", "issue_id", "data_issues"), ("cleaning_operations", "rule_id", "rules"),
    ("cleaning_operations", "suggestion_id", "suggestions"),
    ("rules", "project_id", "projects"), ("rules", "created_by", "users"), ("column_mappings", "project_id", "projects"),
    ("suggestions", "reviewed_by", "users"), ("cleaning_operations", "applied_by", "users"),
]
ONE_TO_ONE = {("quality_reports", "version_id")}

heights = {n: TH + len(s[2]) * RH for n, s in SPEC.items()}
GAPV = 0.62
col_total = {c: sum(heights[n] for n in ORDER[c]) + GAPV * (len(ORDER[c]) - 1) for c in ORDER}
RAILS = 6
HTOP = max(col_total.values()) + 1.2 + RAILS * 0.18
fig, ax = canvas(W, HTOP + 0.3)
TOP = HTOP - RAILS * 0.18 - 0.3
pos = {}
for c, names in ORDER.items():
    y = TOP
    for n in names:
        pos[n] = (COLX[c], y)  # (x trái, y mép trên)
        y -= heights[n] + GAPV


def row_y(t, col):
    names = [r[1] for r in SPEC[t][2]]
    return pos[t][1] - TH - (names.index(col) + 0.5) * RH


def edge_x(t, side):
    return pos[t][0] if side == "L" else pos[t][0] + TW


for n, (c, unused, rows) in SPEC.items():
    x, y = pos[n]
    h = heights[n]
    body = "#F4F4F4" if unused else "white"
    head = "#D9D9D9" if unused else FILL
    ls = "--" if unused else "-"
    ax.add_patch(Rectangle((x, y - h), TW, h, fc=body, ec=EDGE, lw=LW + 0.1, ls=ls, zorder=3))
    ax.add_patch(Rectangle((x, y - TH), TW, TH, fc=head, ec=EDGE, lw=LW + 0.1, ls=ls, zorder=4))
    ax.text(x + TW / 2, y - TH / 2, n, ha="center", va="center", fontsize=8.5, fontweight="bold", zorder=5)
    for i, (kind, name) in enumerate(rows):
        ry = y - TH - (i + 0.5) * RH
        if kind:
            ax.text(x + 0.08, ry, kind, ha="left", va="center", fontsize=8, fontweight="bold", zorder=5)
        ax.text(x + 0.52, ry, name, ha="left", va="center", fontsize=8, zorder=5)


def crow(x, y, d):
    """Chân quạ tại mép bảng; d = +1 nếu đường nối đi sang trái của bảng, -1 nếu sang phải."""
    for dy in (0.1, 0.0, -0.1):
        ax.plot([x - d * 0.2, x], [y, y + dy], c="black", lw=LW, zorder=6)


def bar(x, y, d):
    xx = x - d * 0.14
    ax.plot([xx, xx], [y - 0.1, y + 0.1], c="black", lw=LW + 0.2, zorder=6)


def child_end(t, c, x, y, d):
    if (t, c) in ONE_TO_ONE:
        bar(x, y, d)
    else:
        crow(x, y, d)


def channels(t, p):
    ct, pt = SPEC[t][0], SPEC[p][0]
    if t == p:
        return []
    if ct == pt == "A":
        return ["ML"]
    if {ct, pt} == {"A", "B"}:
        return ["G1"]
    if ct == pt == "B" or (ct == "C" and pt == "B"):
        return ["G2"]
    if ct == pt == "C":
        return ["G2c"]
    return ["G2", "RAIL", "G1"]


# thứ hạng khe: nhịp lồng nhau, đoạn dài nhất nằm gần bảng cha nhất để các đường không cắt nhau
RANK = {}
for ch in ("ML", "G1", "G2", "G2c", "RAIL"):
    items = [(abs(row_y(t, c) - row_y(p, "id")), i) for i, (t, c, p) in enumerate(REL) if ch in channels(t, p)]
    items.sort(key=lambda z: (-z[0], z[1]))
    for rank, (_, i) in enumerate(items):
        RANK[(i, ch)] = rank
CUR = [0]


def take(ch):
    return RANK[(CUR[0], ch)]


for idx, (t, c, p) in enumerate(REL):
    CUR[0] = idx
    ct, pt = SPEC[t][0], SPEC[p][0]
    yc, yp = row_y(t, c), row_y(p, "id")
    if t == p:  # tự tham chiếu: vòng ở mép phải
        x0 = edge_x(t, "R")
        xo = x0 + 0.3
        line(ax, [(x0, yc), (xo, yc), (xo, yp), (x0, yp)])
        crow(x0, yc, -1)
        bar(x0, yp, -1)
    elif ct == pt == "A":
        xv = XA - 0.22 - take("ML") * 0.12
        a, b = edge_x(t, "L"), edge_x(p, "L")
        line(ax, [(a, yc), (xv, yc), (xv, yp), (b, yp)])
        child_end(t, c, a, yc, 1)
        bar(b, yp, 1)
    elif ct == "A" and pt == "B":
        xv = XA + TW + 0.3 + take("G1") * 0.13
        a, b = edge_x(t, "R"), edge_x(p, "L")
        line(ax, [(a, yc), (xv, yc), (xv, yp), (b, yp)])
        child_end(t, c, a, yc, -1)
        bar(b, yp, 1)
    elif ct == "B" and pt == "A":
        xv = XA + TW + 0.3 + take("G1") * 0.13
        a, b = edge_x(t, "L"), edge_x(p, "R")
        line(ax, [(a, yc), (xv, yc), (xv, yp), (b, yp)])
        child_end(t, c, a, yc, 1)
        bar(b, yp, -1)
    elif ct == pt == "B":
        xv = XB + TW + 0.55 + take("G2") * 0.13
        a, b = edge_x(t, "R"), edge_x(p, "R")
        line(ax, [(a, yc), (xv, yc), (xv, yp), (b, yp)])
        child_end(t, c, a, yc, -1)
        bar(b, yp, -1)
    elif ct == "C" and pt == "B":
        xv = XB + TW + 0.55 + take("G2") * 0.13
        a, b = edge_x(t, "L"), edge_x(p, "R")
        line(ax, [(a, yc), (xv, yc), (xv, yp), (b, yp)])
        child_end(t, c, a, yc, 1)
        bar(b, yp, -1)
    elif ct == pt == "C":
        xv = XC - 0.3 - take("G2c") * 0.13
        a, b = edge_x(t, "L"), edge_x(p, "L")
        line(ax, [(a, yc), (xv, yc), (xv, yp), (b, yp)])
        child_end(t, c, a, yc, 1)
        bar(b, yp, 1)
    elif ct == "C" and pt == "A":
        xg2 = XB + TW + 0.55 + take("G2") * 0.13
        yr = HTOP - 0.1 - take("RAIL") * 0.18
        xg1 = XA + TW + 0.3 + take("G1") * 0.13
        a, b = edge_x(t, "L"), edge_x(p, "R")
        line(ax, [(a, yc), (xg2, yc), (xg2, yr), (xg1, yr), (xg1, yp), (b, yp)])
        child_end(t, c, a, yc, 1)
        bar(b, yp, -1)
    else:
        raise SystemExit(f"quan hệ chưa có cách vẽ: {t}.{c} -> {p}")

ly = 0.3
ax.text(0.2, ly, "PK: khóa chính    FK: khóa ngoại    …: còn cột khác", va="center", fontsize=8)
box(ax, 9.3, ly, 0.9, 0.38, "", dashed=True, fill="#F4F4F4")
ax.text(9.95, ly, "Bảng đã thiết kế, chưa sử dụng", va="center", fontsize=8)
save(fig, "hinh_3_4_erd.png")
