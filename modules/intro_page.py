# -*- coding: utf-8 -*-
"""Module 10 — Project Introduction（HTML 项目介绍页内嵌展示）。

在 Streamlit 应用内以 iframe 方式渲染 assets/portfolio.html；
若资源文件缺失，则回退到一段原生 Markdown 简介，保证页面不报错。
"""
from pathlib import Path

import streamlit as st

ASSET_HTML = Path(__file__).resolve().parent.parent / "assets" / "portfolio.html"


def render():
    st.header("📄 Project Introduction")
    st.caption("项目背景、技术栈、模块结构、评分逻辑与自动化边界一览。")

    html_body = ""
    try:
        html_body = ASSET_HTML.read_text(encoding="utf-8")
    except OSError:
        html_body = ""

    if html_body:
        st.components.v1.html(html_body, height=1500, scrolling=True)
    else:
        st.markdown(
            """
### AI-Powered Influencer BD Assistant

面向海外达人营销（Influencer Marketing）的 BD 辅助工作台，覆盖品牌管理、达人入库、
多维评分匹配、开发信草稿、Prompt 模板、BD CRM、回复分析与数据看板。

- **技术栈**：Python · Streamlit · Pandas · Plotly · SQLite
- **驱动方式**：规则 / 模板驱动，核心功能零 API Key
- **演示数据**：内置 30 条样例达人，覆盖美 / 英 / 加 × TikTok / Instagram / YouTube
- **边界说明**：不自动爬取达人、不自动发信、不自动成交；线索录入、建联、谈判与成交由人工完成。
            """
        )
