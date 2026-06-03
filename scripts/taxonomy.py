#!/usr/bin/env python3
"""
Shared taxonomy helpers for industry and role routing.
"""

from typing import Iterator, List


DEFAULT_CODE = "default"


CODE_ALIASES = {
    # Legacy MVP codes -> grouped taxonomy
    "administrative": "office_administrative",
    "accounting_basic": "finance_accounting",
    "customer_service": "customer_service_sales",
    "data_entry": "office_administrative",
    "finance": "finance_accounting",
    "retail": "retail_ecommerce",
    "software_dev": "information_technology",
    "tech": "information_technology",
    "translation": "content_media",
    "translator": "content_media",
    # Planned fine-grained plugin names -> grouped taxonomy
    "content_moderation": "content_media",
    "frontend_dev": "information_technology",
    "legal_assistant": "hr_legal",
    "marketing_execution": "marketing_operations",
    "media_editing": "content_media",
    "online_education": "education_training",
    "product_manager": "product_design",
    "software_testing": "information_technology",
    "telesales": "customer_service_sales",
    # Intake labels and common Chinese aliases
    "互联网/科技": "information_technology",
    "客户服务/呼叫中心": "customer_service_sales",
    "客服": "customer_service_sales",
    "零售/电商": "retail_ecommerce",
    "翻译/本地化": "content_media",
    "行政/文秘": "office_administrative",
    "金融/保险": "finance_accounting",
    "财务/会计": "finance_accounting",
    "教育/培训": "education_training",
    "产品/设计": "product_design",
}


ROLE_KEYWORDS = [
    (
        "office_administrative",
        ["数据录入", "文员", "行政", "档案", "前台", "秘书", "助理", "clerk", "administrative", "receptionist"],
    ),
    (
        "customer_service_sales",
        ["客服", "销售", "呼叫", "电销", "customer service", "sales", "support"],
    ),
    (
        "finance_accounting",
        ["会计", "出纳", "财务", "accounting", "finance", "bookkeeper"],
    ),
    (
        "content_media",
        ["翻译", "编辑", "审核", "标注", "图像", "视频", "translator", "editor", "content"],
    ),
    (
        "information_technology",
        ["开发", "工程师", "测试", "运维", "developer", "engineer", "qa", "devops"],
    ),
    (
        "marketing_operations",
        ["营销", "运营", "推广", "marketing", "operations", "seo", "sem"],
    ),
    (
        "hr_legal",
        ["人力", "招聘", "人事", "法律", "hr", "legal", "recruitment"],
    ),
    (
        "education_training",
        ["教师", "培训", "教育", "teacher", "trainer", "education"],
    ),
    (
        "retail_ecommerce",
        ["零售", "电商", "店员", "收银", "retail", "ecommerce", "cashier"],
    ),
    (
        "product_design",
        ["产品", "设计", "product", "design", "ui", "ux"],
    ),
]

SOFTWARE_DEV_KEYWORDS = [
    "开发",
    "前端",
    "后端",
    "全栈",
    "程序员",
    "软件",
    "developer",
    "frontend",
    "backend",
    "fullstack",
    "engineer",
]

TRANSLATION_KEYWORDS = ["翻译", "译员", "本地化", "口译", "笔译", "translator", "localization"]


def normalize_code(code: str) -> str:
    """Normalize user-provided taxonomy codes and intake labels."""
    if not code:
        return DEFAULT_CODE

    normalized = str(code).strip()
    if not normalized:
        return DEFAULT_CODE

    normalized_lower = normalized.lower().replace("-", "_").replace(" ", "_")
    return CODE_ALIASES.get(normalized_lower) or CODE_ALIASES.get(normalized) or normalized_lower


def map_role_to_category(role: str) -> str:
    """Map a free-text role title to the grouped taxonomy."""
    if not role:
        return DEFAULT_CODE

    role_lower = role.lower()
    for category, keywords in ROLE_KEYWORDS:
        if any(keyword in role_lower for keyword in keywords):
            return category

    return DEFAULT_CODE


def resolve_profile_category(role: str = "", industry: str = "") -> str:
    """Prefer role-specific routing, then fall back to the user's industry."""
    role_category = map_role_to_category(role)
    if role_category != DEFAULT_CODE:
        return role_category

    return normalize_code(industry)


def iter_transition_path_codes(role_category: str, role: str = "") -> Iterator[str]:
    """
    Yield candidate transition path plugin codes in priority order.

    Some high-quality path files still use the MVP's fine-grained names. Keep
    those as compatibility fallbacks while the grouped path plugins are filled.
    """
    raw_code = str(role_category or "").strip().lower().replace("-", "_").replace(" ", "_")
    canonical = normalize_code(raw_code)
    role_lower = (role or "").lower()

    candidates: List[str] = [canonical]

    if canonical == "customer_service_sales":
        candidates.append("customer_service")
    elif canonical == "information_technology":
        if raw_code == "software_dev" or any(keyword in role_lower for keyword in SOFTWARE_DEV_KEYWORDS):
            candidates.append("software_dev")
    elif canonical == "content_media":
        if raw_code == "translator" or any(keyword in role_lower for keyword in TRANSLATION_KEYWORDS):
            candidates.append("translator")

    if raw_code and raw_code not in candidates:
        candidates.append(raw_code)

    seen = set()
    for candidate in candidates:
        if candidate and candidate not in seen:
            seen.add(candidate)
            yield candidate
