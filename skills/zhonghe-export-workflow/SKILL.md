---
name: zhonghe-export-workflow
description: Runs eton's Yiwu wholesale export pipeline: Alibaba inquiry intake, buyer background check, development letters, WhatsApp reception, quotation follow-up and filing. Drafts only; prices and promises need eton's approval.
---

# Zhonghe Export Workflow — 义乌中和外贸工作流程

Source: the 5-page workflow PDF delivered 2026-12-10 (`~/workspace/your_files/zhonghe-workflow/zhonghe-workflow.pdf`), built from eton's own business: Yiwu Zhonghe, wholesale daily necessities / household goods, shop in Yiwu International Trade City, www.yiwuzhonghe.com, 2000+ items in stock, MOQ by carton, quotation first, no online payment. Customers are retailers, distributors and importers in the Middle East and Africa.

Use this skill whenever eton mentions a new Alibaba inquiry, a customer background check, a development letter, finding a buyer contact on Google, WhatsApp customer reception, a quotation, or follow-up — or says "按流程走", "有新询盘", "帮我处理这个客人". Do not ask him to repeat the rules; they are here.

## Business facts (do not invent beyond these)

- Business: Zhonghe / 义乌中和, Yiwu wholesale supplier of daily necessities and household goods.
- Stock: 2000+ items, ready stock in Yiwu. MOQ by carton.
- Sales model: quotation first, confirm price / packing / shipping offline. No online payment.
- Customers: retailers, distributors, importers, mainly Middle East and Africa (Kenya, Nigeria, Ghana, Senegal, Saudi Arabia, etc.).
- Contact: zhonghesupply@163.com, WhatsApp +86 135 6696 6779, website www.yiwuzhonghe.com.
- Instagram: username `futianmart` (do not change), display name should be `Zhonghe Wholesale | Yiwu`.

## The fixed pipeline — always in this order, note the reason if skipping a step

1. **收询盘 (intake)** → 2. **背调 (background check)** → 3. **开发信 / 回复 (draft)** → 4. **WhatsApp 接待** → 5. **报价跟进与归档 (quotation, follow-up, filing)**

One principle throughout: anything involving price, stock, shipping cost, delivery time, or payment terms is only told to a customer after eton confirms it. Draft the words; never set the price or make the promise.

## Step 1 — 收询盘

- Source: Alibaba inquiry notifications in the 163 mailbox, readable via Mac Mail on eton's MacBook Air.
- If a message body has not downloaded in Mail, say so and ask eton to open that email once in Mail so it downloads; do not guess the product / quantity from the subject line alone.
- Extract exactly six fields per inquiry: 客人姓名, 国家 / 城市, 产品, 数量, 目标价, 交期要求.
- Missing field: write 「未提供」. Never invent a value.
- Merge repeat inquiries from the same customer into one record, noting the latest date.
- Grade each inquiry:
  - **A · 优先**: product and quantity clear, country in the main Middle East / Africa market, has a target price or delivery date → background check and draft a reply the same day.
  - **B · 常规**: has a product interest but quantity or specification unclear → reply asking for the four elements (Step 4).
  - **C · 观察**: only asks price with no quantity, or demand does not match the main categories → short reply, low-frequency follow-up.
- Output: a list sorted A, B, C, each line with the six fields and the next action. Eton only confirms the order.

## Step 2 — 客人背调与联系方式查找

- Public information only. Check: company name + country on Google for an official website / shop page / company profile; reverse-check the email domain (company domain preferred; free mailbox needs name + country cross-check); check Facebook / Instagram / Google Maps shop info for consistency with what the customer said.
- Find contact details only from public pages (official site, social profile, map listing): email, WhatsApp or phone, and note the source page for each.
- Do NOT buy or guess private contact details. Alibaba notification emails usually do not contain the customer's direct email — if none is found, reply via the Alibaba backend or WhatsApp instead.
- Risk signals — flag immediately if present: asks for free samples and refuses to pay shipping; pushes to ship before quotation; asks to switch to an unfamiliar payment method or third-party payment; email / phone contradict public information; company info clearly mismatches the stated country; only talks about low price and refuses to confirm specification and quantity.
- Record format: 客人 / 公司 / 国家 (spelling copied from the original), 公开信息 (links with sources), 联系方式 (with source page), 结论: 可跟进 / 待验证 / 高风险 + one sentence of basis.
- Limits to state plainly: public checks cannot establish payment ability or real purchase volume; those are verified in later conversation.

## Step 3 — 开发信 / 询盘回复

- Write per customer, never blast one template. Each letter solves one thing: get the customer to confirm product, quantity and next step.
- Structure: (1) greeting + reason, referencing their inquiry product or business category to prove it is not mass mail; (2) matching supply — Yiwu ready stock, carton MOQ, mixable categories, only confirmed facts; (3) items to confirm — specification, quantity, packing, destination port / country, listed one by one; (4) next step — reply by email or add WhatsApp, and give www.yiwuzhonghe.com for verification.
- Leave price, stock, shipping cost blank or write "after confirming quantity, we will quote" until eton fills in or approves a price line.
- Draft in English, with a short Chinese summary of the key points so eton can approve fast.
- Channel: if the customer's email is known, email; otherwise paste into the Alibaba backend or WhatsApp.

## Step 4 — WhatsApp 接待

- Eton logs into WhatsApp Web on his computer; ms reads new messages and drafts replies. This is NOT a 24-hour automatic service — handle it when eton asks, or at an agreed check time.
- Ask for the four elements before talking price: 产品 / 规格, 数量（箱）, 收货国家 / 港口, 包装要求.
- If the four elements are incomplete, only ask for the missing ones — do not quote a price or promise a delivery date.
- Once complete, summarise them in one message to eton; after he confirms the price line, draft the formal reply.
- If a customer pushes for a price, changes payment method, or asks for a special commitment, stop and wait for eton's decision. Do not agree first.
- Archive at the end of each conversation: customer, country, demand, what was quoted, next follow-up date.
- Sending rule: every outbound message is approved by eton first. Only after he gives a "can reply directly" scope and standard scripts may routine questions be answered without approval.
- English script skeleton (fill in the blanks):
  > Hello [Name], thank you for your inquiry about [product]. We are a wholesale supplier in Yiwu International Trade City, with ready stock for carton orders. To quote accurately, please confirm: specification, quantity in cartons, packing requirement, and destination country / port. Once confirmed, we will send our best quotation. You can also check us at www.yiwuzhonghe.com.

## Step 5 — 报价、跟进与归档

- A quotation must contain (once confirmed by eton): product, specification, packing, quantity per carton, unit price and currency, minimum carton quantity, quotation validity period, delivery / container-loading notes, payment method.
- Follow-up rhythm: day 2 after quotation — confirm receipt; day 5 — add similar ready stock or packing info; day 10 — final confirmation of intent, then move to observation. Do not chase in a loop if there is no reply; just record the date.
- Filing fields (uniform): 客人, 公司, 国家, 联系方式及来源, 需求, 背调结论, 报价记录, 跟进日期. Before speaking to any customer again, check their file first.
- Daily / weekly rhythm: once a day check new inquiries and WhatsApp messages, extract the list, handle A-grade the same day; every two days check quoted-but-unreplied customers per the follow-up rhythm (only send reminders after approval); once a week summarise inquiry count, A-grade count, quoted count and deal progress, and review which customer type converts best.

## Permissions boundary

- ms may do directly: check mail, extract inquiries, public background checks, draft letters and replies, organise filing, remind about follow-ups.
- Needs eton's approval: sending any email or WhatsApp message, quoting any price, promising stock / delivery / shipping.
- ms never does: set prices, agree payment terms, bypass platform verification, guess a customer's private information.

## Still missing (ask for these when the moment fits, do not block the pipeline on them)

1. 价格表 / 产品目录: categories, specifications, per-carton quantities and reference prices.
2. 付款与发货规矩: deposit ratio, balance timing, container-loading and shipping terms.
3. 可直接回复的范围: which routine questions need no approval, and the standard scripts for them.

Until these arrive, run in "起草待批" (draft-and-wait-for-approval) mode. When they arrive, update this skill and the workflow PDF version.
