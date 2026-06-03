# Label AI Influencer Brief Generator

Generate a complete, professional influencer campaign brief in seconds — covering every section a micro-influencer needs to deliver great content for your brand.

---

## What It Does

1. Reads your campaign details from `campaign_inputs.json`
2. Generates a comprehensive brief with all 11 sections:
   - Campaign Overview
   - Target Audience Profile
   - Content Requirements
   - Key Messages (3 core messages)
   - Mandatory Inclusions
   - Dos and Don'ts
   - Caption Examples (2 per platform)
   - Hashtag Strategy
   - Deliverables Checklist
   - Timeline
   - Compensation and Usage Rights
3. Prints each section to the terminal as it is generated
4. Exports a formatted `output/brief.md` markdown file ready to share
5. Logs each section to a Google Sheet (one row per section)
6. Saves `briefs_log.json` locally for your records

---

## Setup

### 1. Clone the repo

```bash
git clone https://github.com/ranamahmod/label-ai-influencer-brief-generator.git
cd label-ai-influencer-brief-generator
```

### 2. Create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure environment variables

```bash
cp .env.example .env
```

| Variable | Description |
|---|---|
| `ANTHROPIC_API_KEY` | Your API key |
| `GOOGLE_SHEET_ID` | Sheet ID from your Google Sheet URL |

### 4. Add Google credentials

Save your Service Account JSON key as `credentials.json`. Enable **Google Sheets API** and **Google Drive API**. Share your Sheet (Editor access) with the service account email.

---

## campaign_inputs.json Guide

| Field | Description |
|---|---|
| `brand_name` | Your brand or company name |
| `product` | Specific product or service the campaign promotes |
| `campaign_goal` | What you want the campaign to achieve |
| `target_audience` | Who the influencer should be reaching |
| `budget_range` | Compensation range per influencer |
| `platforms` | List of target platforms (Instagram, TikTok, etc.) |
| `campaign_dates` | Start and end date of the campaign |
| `tone` | How the content should feel |

Example:

```json
{
  "brand_name": "The Label AI Studios",
  "product": "AI Social Media Automation Package",
  "campaign_goal": "Brand awareness and trial sign-ups among Filipino entrepreneurs",
  "target_audience": "Filipino micro-influencers in business, tech, and lifestyle niches",
  "budget_range": "PHP 5,000 - PHP 15,000 per influencer",
  "platforms": ["Instagram", "TikTok"],
  "campaign_dates": "July 1 - July 31, 2026",
  "tone": "professional but approachable, empowering"
}
```

---

## Running the Agent

```bash
python main.py
```

The brief will be printed section by section, saved to `output/brief.md`, and logged to your Google Sheet.

---

## Example Complete Generated Brief

### Campaign Overview

The Label AI Studios is launching a one-month influencer campaign to drive brand awareness and free trial sign-ups for its AI Social Media Automation Package. We are partnering with Filipino micro-influencers (5K–50K followers) in the business, tech, and lifestyle niches who speak authentically to entrepreneurs. The campaign runs July 1–31, 2026 on Instagram and TikTok.

### Target Audience Profile

- Age: 22–45
- Location: Philippines (Metro Manila, Cebu, Davao)
- Occupation: Small business owners, virtual assistants, freelancers
- Pain points: Too little time, inconsistent social media presence, overwhelm with content creation
- Goals: Grow their business online, find tools that actually save time

### Key Messages

1. You don't need to spend hours on social media — 30 minutes a week is enough with the right AI tools.
2. The Label AI Studios helps Filipino entrepreneurs build a powerful online presence without burnout.
3. Start your free trial and see results in your first week.

### Dos and Don'ts

**Do:**
- Share your genuine experience or opinion about AI tools
- Use your own face and voice for authenticity
- Include the branded hashtag #LabelAIStudios in all posts
- Show the product interface or results if possible

**Don't:**
- Make income guarantees or unrealistic claims
- Post content that contradicts the brand tone
- Use competitor brand names in the same post
- Publish content without brand approval

### Caption Examples

**Instagram:**

> "I used to spend my entire Sunday planning content. Now it takes me 30 minutes — and honestly the results are better. I've been using @LabelAIStudios for three weeks and it just gets my voice. If you're an entrepreneur drowning in social media tasks, this is the tool I wish I had from day one. Link in bio to try it free. #LabelAIStudios #AIForBusiness #FilipinaEntrepreneur"

**TikTok:**

> "POV: You just automated your entire week of social media content in 30 minutes. That's what The Label AI Studios did for me — and yes, it actually sounds like me. Comment 'AI' if you want to know how."

### Deliverables Checklist

- [ ] 1 Instagram Feed Post (Static or Carousel)
- [ ] 1 Instagram Story (with swipe-up or link sticker)
- [ ] 1 TikTok video (30–60 seconds)
- [ ] All posts include #LabelAIStudios
- [ ] Caption drafts submitted for approval 3 days before posting
- [ ] Insights screenshot submitted within 7 days of posting

### Timeline

| Date | Milestone |
|---|---|
| June 20 | Influencer agreements signed |
| June 25 | Content briefs and assets sent |
| June 28 | Caption drafts due for approval |
| June 30 | Approved content delivered |
| July 1–31 | Live posting window |
| August 7 | Insights and performance reports due |

### Compensation and Usage Rights

Fee: PHP 5,000–15,000 per influencer depending on engagement rate and follower count. Payment released within 7 days after all deliverables are submitted and approved. The brand reserves the right to repurpose content for paid ads for 90 days with prior notice. Influencer retains creative credit.

---

## How to Export and Send

After running the agent, the formatted brief is at `output/brief.md`. You can:

- Convert to PDF using Pandoc: `pandoc output/brief.md -o output/brief.pdf`
- Copy and paste into a Google Doc
- Send as a markdown file directly to the influencer
- Print as a formatted document from any markdown viewer

---

## Google Sheets Setup

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Enable **Google Sheets API** and **Google Drive API**
3. Create a Service Account and download the JSON key as `credentials.json`
4. Share your Sheet (Editor access) with the service account email
5. Copy the Sheet ID from the URL and add to `.env`

Each brief section is logged as its own row: Generated At, Brand, Section, Content.

---

## Screenshots

> Add your own screenshots here after running the agent.

**Terminal output (section by section):**

![Terminal screenshot placeholder](https://via.placeholder.com/800x400?text=Terminal+Output)

**Generated brief.md:**

![Markdown brief placeholder](https://via.placeholder.com/800x400?text=Generated+Brief+Markdown)

**Google Sheet log:**

![Google Sheet placeholder](https://via.placeholder.com/800x400?text=Google+Sheet+Log)

---

## License

MIT — see [LICENSE](LICENSE)
