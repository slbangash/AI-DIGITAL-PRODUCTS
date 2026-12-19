# Shopify setup (Pakistan-based store)

## What's in this folder

| File | What it is |
|---|---|
| `products.csv` | The three products, ready to import. They import as **drafts**: nothing is published until you publish it. |
| `sections/citation-formatter.liquid` | A free interactive tool for the store: formats Pakistani case citations (PLD, SCMR, CLC, YLR, MLD, PCr.LJ). Useful as a reason for lawyers and students to visit. |
| `sections/order-and-notice.liquid` | Payment instructions and the "not legal advice" notice, for product pages. |

## 1. Payments: check first

**Shopify Payments is not available to stores based in Pakistan** (per several 2026 guides; confirm on Shopify's supported-countries page). Use one of these instead:

| Option | What it takes | Notes |
|---|---|---|
| **Manual payment** (bank transfer, JazzCash/Easypaisa by hand) | Nothing extra | Settings → Payments → Manual payment methods. You confirm each payment yourself, then mark the order paid. Simplest way to start. |
| **Safepay** app | Merchant account with Safepay | Advertises Shopify checkout; accepts cards, Raast, JazzCash, Easypaisa. Quoted at ~2.9% + Rs 30 for domestic cards (Jan 2026, unverified). |
| **PayFast** app | Merchant account with PayFast | Listed on the Shopify App Store. More than one listing exists: check the developer before installing. |

Gateways like Safepay and PayFast usually ask for business documents (for example NTN or business registration) before approving a merchant. Check their requirements before you rely on them.

The Shopify subscription itself is billed in USD, so you need a card that works for international payments.

## 2. Import the products

Products → Import → choose `products.csv`. Then, for each product:
1. Replace **YOUR BRAND** (Vendor) with your publication brand.
2. Add a product image.
3. Attach the files for delivery (next step).
4. Change the status from **Draft** to **Active** when ready.

## 3. Deliver the files automatically

Install Shopify's free **Digital Downloads** app, open each product in it, and upload the files (for the Brief Drafting Kit: `Brief-Drafting-Kit.zip`). Buyers then get a download link by email after payment.

With manual payment, the link is sent when you mark the order as paid.

## 4. Add the sections to your theme

Online Store → Themes → ⋯ → **Edit code** → Sections → **Add a new section**:
- name it `citation-formatter`, delete the starter code, paste in the contents of `sections/citation-formatter.liquid`, save;
- repeat for `order-and-notice`.

Then **Customize** the theme:
- create a page called "Free Citation Tool" and add the **Citation formatter** section to it;
- on the product template, add the **Order info & notice** section.

These sections work in Online Store 2.0 themes (Dawn and other current Shopify themes).

## 5. Before launch

Read `../docs/bar-council-check.md`. Sell under a publication brand, and don't offer advice or drafting services through the store.
