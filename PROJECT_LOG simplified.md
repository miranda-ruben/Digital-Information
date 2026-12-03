# UniGuideAI – Project Log

## Milestone 1 – 12 October 2026
- Identified administrative difficulties experienced by Erasmus students.
- Defined the target users and potential customers.
- Developed the initial value proposition.
- Conducted customer and user validation.

**Team:** Nelson Costa Alves, Ruben Miranda Lopes, Rayan Essifi

---

### Problem

Sometimes it can be tough to track every administrative document, procedure and deadline you need as a university student. The main reason is that so many documents are spread across university webpages, PDFs or emails, making it difficult and time-consuming to find the correct information. This problem often occurs whenever students face administrative situations, such as semester registration, Erasmus mobility or requests for specific documents.

In addition, the administrative offices are overloaded by repetitive questions from different students alongside their day-to-day workload. This can delay their answers and potentially leave students with less time to complete their deadlines, or even make them miss certain deadlines.

### Who are the Users?

- **Users:** University students, particularly those dealing with Erasmus/mobility, semester registration or other administrative procedures.
- **Potential customer and payer:** The university or its international office, if the service reduces repetitive enquiries and improves access to information.
- **Initial target segment:** The university reports over 7200+ students across Bachelor, Master, PhD and Medicine, and 643 administrative and financial staff. This is the potential institutional reach, not the number of students confirmed to need or use the product.

**Sources:**
- https://www.uni.lu/en/about/profile/highlights/highlights-2024/facts-and-figures/
- https://www.uni.lu/en/about/profile/facts-figures/

### Existing Alternatives

As of right now, students must rely completely on themselves: email, the University webpage, and contacting the University administration.

### Value Proposition

For university students who need help navigating administrative procedures, UniGuide AI is an AI-powered administrative guidance assistant that identifies relevant documents, steps and deadlines using official university information.

### Why AI is Needed

AI is needed to automate certain repetitive tasks and respond to the same questions repeatedly. It would also be faster for both student and office, and more flexible.

### Who Pays?

Our initial thought is that the university would offer this service, as it includes official university information. By offering it to their students, it would help the administrative offices deal with fewer repetitive questions, and students would wait less time for documents to reach them.

---

## Two Interviews

### Interview 1

- **Role:** Business Administration student, 5th semester (returned from Erasmus last semester)
- **Date:** 9.10.2026
- **Length:** 20 min

**Notes:**
1. Deals with mobility (Erasmus last semester) and with semester registration every semester.
2. Last case: registering for the 5th semester, the portal showed the 4th semester. She had to contact the administration to have it changed, and also asked her coordinator, because the information contradicted what she expected.
3. Time: it took 1-2 weeks until she knew what to do, about 2 weeks for her last registration.
4. Cost: nothing money-wise, "only time".
5. Stress 6/10: she did not want to be late for registration since classes were starting and did not want the university to think she had failed her last semester.
6. Workarounds: asks friends, emails to be sure, searches online for documents, and uses AI for the Erasmus part. *"Each one helps in its own way but is often not enough to solve an issue by itself, there is always some work or research to do afterwards."*
7. What she would change: information that is more condensed and specific, with everything in one place.

### Interview 2

- **Role:** Applied Information student, 1st semester
- **Date:** 9.10.2026
- **Length:** 15 min

**Notes:**
- So far only the registration and one deadline: his registration is his only real "search and wait" experience at the university for the moment.
- Time: the whole registration took about 4 weeks to be accepted, and he had to redo his document twice because another document was needed.
- Sources: mostly friends, the rest from the website. The teacher did not explain how to send an assignment so the class group had to ask.
- Moodle information is a bit confusing: notifications mix homework, teacher messages, and events or news.
- Cost: no spending money-wise.
- Stress about 5/10: a teacher emailed asking whether he really wanted to enroll in that course, which stressed him.
- Workarounds: a bit of everything. AI tools for the general part, but for specifics he asks friends more often.
- What he would change: quicker, easier access to the student guichet, which would be "so much better".

------------------------------------------------------------------------------------------------------------------------------------

## Milestone 2 – 19 October 2026
- Compared the Gemini and Groq APIs.
- Conducted experiments using ten Erasmus-related questions.
- Selected Gemini as the initial AI solution.
- Created the initial architecture and development plan.
- Estimated API usage costs.

### 1. Two approaches compared
Criterion | Gemini | Groq |
Model tested | `gemini-3.8-flash` | `openai/gpt-oss-120b` |
Request success rate | 10/10 (100%) | 8/10 (80%) |
Average successful-request latency | 24.89 seconds | 7.68 seconds |
Estimated cost for 3,000 actions/month | $36.00 | $5.85 |
Observed failures | Slow responses | Two HTTP 429 rate-limit errors |

### 2. Experiment

`experiment.py` sends ten realistic Erasmus-administration questions to the
gemini model. It records per-case success and latency, then calculates success
rate and average latency in `experiment_answers.json`.


**Result (17 October 2026):** 0/10 cases succeeded (0% success rate) and
average request latency was 0.189s. All ten calls returned HTTP 429
`RESOURCE_EXHAUSTED`: the free-tier daily request quota for this model was
already exhausted. 

**Result (17 October 2026):** 9/10 cases succeeded (90% success rate) and 14.939s. 9 calls were sucessful while one call returned ServerError: 503 UNAVAILABLE due to high demand. 

**Result (19 October 2026):** Gemini API had 10/10 requests succeeded (100%), with an average latency of 24.89 seconds, while GROQ had 8/10 requests succeeded (80%), with an average latency of 7.68 seconds. 

## 3. Chosen approach, three limitations, and what would make you switch
We chose the Gemini Flash API for this project, because we don't have to train the model and it is free. We asked the API already 10 questions in the Experiment above specifically about Erasmus. 


The main limitations are:

**Service availability:** If Google's API is unavailable or the request quota is exhausted, students may not receive an answer.

**Answer accuracy:** The model may generate incorrect information or misunderstand university rules, so answers should be checked against official university sources.

**Provider dependency:** The project depends on Google's API, its pricing, its model availability and its usage limits.

What would make us switch, is an API that doesn't have such a low response quota but at the same time be free, that seems like the biggest issues for us as of right now. 
### 4. Architecture Sketch
(Found in UniAiGuide - M2.pdf)

### 5. First cost estimate

Google Gemini API pricing:
<https://ai.google.dev/gemini-api/docs/pricing>, checked 17 October 2026.
The listed paid rate for Gemini 3.8 Flash through 31 December 2026 is
$0.75 per 1M input tokens and $3.75 per 1M output tokens.

Assumption for one student action: 1,000 input tokens and 3,000 output tokens.

Calculation:
(1,000 × $0.75 / 1,000,000) + (3,000 × $3.75 / 1,000,000)
= $0.00075 + $0.01125
= $0.012 per action


At 100 actions per day for 30 days, the model-only estimate is
3,000 × $0.012 = **$36/month**.

### Plan to the MVP

### A. Tasks leading to M3 — MVP

| # | Task | Responsible member | Target date |

| 1 | Finalize MVP scope, user journey, and acceptance criteria | Rayan Essifi | 21 Oct |

| 2 | Select and organize official university sources for the initial use cases | Nelson Costa Alves | 25 Oct |

| 3 | Build the basic application interface and project setup | Ruben Miranda Lopes | 27 Oct |

| 4 | Implement the Gemini prompt and response format for administrative questions | Ruben Miranda Lopes | 30 Oct |

| 5 | Implement the mechanism for providing relevant official information to the AI | Nelson Costa Alves | 2 Nov |

| 6 | Connect the user interface to the AI feature and complete the main user flow | Rayan Essifi | 5 Nov |

| 7 | Test the end-to-end flow using realistic student questions; record bugs | All three | 8 Nov |

| 8 | Fix priority bugs, handle missing or uncertain information, and improve responses | Ruben (AI), Nelson (sources), Rayan (interface/integration) | 11 Nov |

| 9 | Finalize setup instructions, `.env.example`, architecture diagram, and README | Ruben Miranda Lopes | 12 Nov |

| 10 | Verify that the application starts on another team member's laptop | Nelson Costa Alves | 13 Nov |

| 11 | Record the three-minute demo, list known limitations, and prepare M3 summary | All three; Rayan coordinates | 15 Nov |

| 12 | Submit the working MVP, repository link, video, and one-page summary | Team lead | 16 Nov |

------------------------------------------------------------------------------------------------------------------------------------

## Milestone 3 – 16 November 2026
- Implemented the working MVP.
- Connected the frontend to the Flask backend.
- Integrated official university documents.
- Implemented source retrieval and citation validation.
- Updated the AI model and cost estimate.
- Recorded the MVP demonstration video.

### How to Run UniGuideAI

**Requirements:** Python 3.10 or newer, an internet connection, and a Google Gemini API key.

1. Clone the repository and open the project folder:
   git clone https://github.com/miranda-ruben/Digital-Information.git
   `cd Digital-Information`

2. Install the required dependencies:
   `pip install -r requirements.txt`

3. Copy `.env.example` to a new file named exactly `.env` (same folder as `app.py`) and put your own Gemini API key in it (from https://aistudio.google.com). Optional: `GEMINI_MODEL=gemini-3.5-flash-lite`. Never commit `.env`.

4. Start the application:
   `python app.py`

5. Open http://127.0.0.1:5000 in your browser and ask an Erasmus-related question.

### Run the automated tests
They use a fake Gemini: no API key, no internet, no quota.

    pip install -r requirements-dev.txt
    python -m pytest

They check that:
- no matching source gives the refusal, and Gemini is not called;
- an answer citing a link that is not approved is rejected;
- Gemini errors (429, 503, others) give a clear message, no internal details;
- the right pages are selected and every source file has a URL and valid date;
- only the question and the selected pages are sent to Gemini;
- debug mode is off and a broken request returns 400;
- the scoring script counts correctly.

### Run the key-point evaluation
`expected_answers.json` lists the key points each of the 20 answers must contain.

    python experiment.py                                    # writes experiment_results.json
    python score_key_points.py experiment_results.json      # scores the key points
    python score_key_points.py evaluation_before.json experiment_results.json   # before vs after

Gemini judges, for each key point, whether the answer contains it; the script counts the results.
A refusal or error scores 0. Details are saved in `*_scores.json`. Scores can vary by a point or two between runs.

### Architecture and data flow
1. The student asks a question in the browser (`index.html`).
2. `POST /ask` in `app.py` selects the 6 best matching documents from `university_sources/` (27 official uni.lu documents, each with URL, office and last-checked date).
3. No match: the refusal text is returned and Gemini is not called.
4. Otherwise `prompt.py` (`build_prompt`) builds the prompt. All instructions live in that file.
5. The prompt is sent to Gemini (`gemini-3.5-flash-lite`, set by `GEMINI_MODEL`).
6. `check_source` rejects any answer that cites a link outside the approved sources.
7. The browser shows the answer with numbered references and the list of official sources with last-checked dates.

**What leaves our system:** only the student's question and the text of the selected official documents, sent to Google's Gemini API. The API key stays in `.env`. The app does not store questions or answers.

**Errors:** 429 → "request limit reached", 503 → "temporarily unavailable", anything else → generic message.

### Evaluation Across Six Dimensions
Output quality: Assessed against the expected key points of twenty predefined Erasmus questions.
Cost per answer: Calculated using token consumption and Gemini pricing.
Response time: Measured through experiment runs, including average latency.
Data requirements and handling: Evaluated based on the official University information supplied to the model and external API usage.
Failure modes: Incomplete answers, unsupported information, invalid citations and API errors; handled through safeguards and user-facing messages.
Vendor lock-in: Dependence on Gemini-specific API functionality and the effort required to migrate to another provider.

### Answer Quality Evaluation

The original Erasmus test questions have been updated to include more specific University of Luxembourg administrative procedures.

The revised questions and their expected key points are available in [`expected_answers.json`](expected_answers.json).

The results of the Gemini answer evaluation, including incomplete answers, unnecessary refusals and identified limitations, are documented in [`gemini_answer_analysis.md`](gemini_answer_analysis.md).

The same twenty questions are used for every test run to evaluate improvements in answer accuracy and completeness.

### Updated Cost Estimate
New model: Gemini-3.5-flash-lite
Development: We used the new free model of Gemini API for the development and testing, as this version is better suited for our project, mostly intended for lightweight tasks, and offers lower estimated API costs. 

Production assumption: For a future production version, we assume paid API usage.

According to Google Cloud pricing, Gemini 3.5 Flash-Lite costs $0.30 per million input tokens and $2.50 per million output tokens at standard global rates.

One action means one student submitting an Erasmus-related question and receiving one AI-generated answer.

Assuming 1,000 input tokens and 3,000 output tokens per action:

Estimated cost per action: $0.0078

Estimated usage: 100 actions per day × 30 days = 3,000 actions per month

Estimated monthly API cost: $23.40

Hosting: <where the app runs and its monthly cost>

Target users: University of Luxembourg students

Potential customer: University administration. The proposed business model is to offer the service to the university rather than charge students individually. Price: <price for the international office>

Conclusion: This new Gemini model is cheaper, potentially faster and more adequate for the idea of UniGuideAI.

### Current MVP Implementation (Technology: Python, Flask, HTML, JavaScript, Gemini API)
The current prototype provides:
•	A web interface where students can ask administrative questions.
•	Integration with the Google Gemini API through a Python Flask backend.
•	Automatic loading of official university documents from .md files.
•	Answers with citations to approved university sources and their last-checked dates, shown as a source list.
•	Refusal handling when information is unavailable.
•	Error handling for API rate limits and temporary service failures.
•	Automated tests and automatic key-point scoring.

Unlike general-purpose chatbots, UniGuideAI focuses on University of Luxembourg administrative procedures by selecting relevant official university documents and providing answers with source citations.

### Known Limitations
1. Limited retrieval precision: The application selects relevant documents using keyword matching but does not retrieve individual passages.
2. No independent deadline validation: Deadlines mentioned in generated answers are not automatically verified against the source documents.
3. No factual citation verification: The application checks that citation URLs are approved, but does not verify that every generated statement is supported by the cited source.
4. Free-tier rate limits (about 15 requests per minute) can block evaluation runs.
5. Key-point scoring uses an AI judge, so scores are approximate.

Demo video: https://youtu.be/XVTN6Es4FE8

------------------------------------------------------------------------------------------------------------------------------------

## Milestone 4 – 30 November 2026
- Expanded the evaluation dataset to 20 questions.
- Evaluated 92 expected key points.
- Identified five issues and three failure cases.
- Improved prompt instructions and website readability.
- Reduced API rate-limit errors during evaluation.
- Increased overall key-point coverage from 78.3% to 81.5%.

### Before:
### Five Issues:
   1. Incorrect source URLs (Q17)
   2. Poor readability and repetitive links (Q11)
   3. Missing academic-year warnings (Q11)
   4. API rate-limit errors (Q16, Q19, Q20)
   5. Incomplete answers (Q10)
   
### Evaluation Results (Before → After)
   Evaluation questions: 20 → 20
   Successful API requests: 85% → 100%
   Key points covered: 72/92 → 75/92
   Overall key-point coverage: 78.3% → 81.5%
   Average score per question: 74.8% → 81.2%
   Questions with zero points: 3 → 2
   API rate-limit errors: 3 → 0

Overall key-point coverage improved by 3.2 percentage points, and no API rate-limit errors occurred during the updated experiment.

### After:
   1. Prompt instructions are stricter in terms of citation and evaluations
   2. Added clickable links, better spacing, better readability, numerations
   3. Explicitly added instructions to identify academic years and more warnings about outdated information
   4. 5 second delay added between evaluations to reduce exhaustion
   5. Prompt instructions improved to cover all requirements

   6. Source links shown in the interface; debug mode turned off; 27 official documents

### Three Failure cases:
   1. Q17: Fabricated source URL 
   
   "question": "which students are eligible for the mobility grant?",
    "expected_key_points": [
      "Explain that Erasmus+ grants are available to eligible students participating in Erasmus+ mobility.",
      "Explain that local mobility under 100 km receives no contribution to living costs under the 2025/2026 funding rules.",
      "Only students receiving a contribution to living costs are eligible for the travel allowance and fewer-opportunities top-up.",
      "Eligible students receive the Erasmus grant automatically without needing to submit a separate grant application."
    ],
    "answer": "Regarding Erasmus+ grants, eligible students receive the grant automatically and do not need to apply, provided they meet the eligibility criteria https://www.uni.lu/en/mobility/outgoing-student-mobility/erasmus/erasmus-before-study-exchange/ (Last checked: 12.11.2026). \n\nThe specific residence clause and conditions state that students completing a mobility period in their country of origin are not eligible for an Erasmus+ grant if they are not temporarily living in another country during the semester preceding the mobility period https://www.uni.lu/wp-content/uploads/sites/9/2025/07/08160616/Financement_Financial_-Erasmus_25-26_FR-EN.pdf (Last checked: 12.11.2026). Additionally, the Erasmus+ grant may not be combined with a Mobility Fund grant from the University of Luxembourg for the same mobility period, and students who refuse or cancel an allocated Erasmus+ place will no longer be eligible for an Erasmus+ or Mobility Fund grant during that academic year https://www.uni.lu/wp-content/uploads/sites/9/2025/07/08160616/Financement_Financial_-Erasmus_25-26_FR-EN.pdf (Last checked: 12.11.2026).\n\nRegarding other mobility grants mentioned in the sources, Bachelor students who go as free movers to an institution outside the Greater Region may be eligible for the University's Fonds de mobilite https://www.uni.lu/en/mobility/outgoing-student-mobility/free-mover/ (Last checked: 14.11.2026). However, please note that free-mover mobilities are no longer offered and requests are not processed from the academic year 2026/27 onward https://www.uni.lu/en/mobility/outgoing-student-mobility/free-mover/ (Last checked: 14.11.2026). \n\nIf you have questions about Erasmus+ or student mobility and need clarification, it is recommended to contact the International Relations Office (BRI), as it is responsible for coordinating Erasmus+ student mobility https://url.com (Last checked: unknown).",
    "latency_ms": 1539.8


   2. Q11: Missing academic-year warning

   "question": "I'm preparing for my Erasmus exchange and need to understand the financial support available. What are the key components of the Erasmus grant, including the monthly grant, travel contribution, and fewer-opportunities top-up, and how do they relate to the duration of my mobility?",
    "expected_key_points": [
      "Understand that the Erasmus grant consists of a monthly grant, a travel contribution, and a potential fewer-opportunities top-up.",
      "The monthly grant is based on the destination country and is paid for each month of mobility.",
      "The travel contribution depends on the distance between the home and host universities.",
      "Eligible students may receive a fewer-opportunities top-up if they meet specific criteria.",
      "The grant is calculated based on the minimum and maximum funded mobility durations.",
      "Clearly state that the financial figures apply to the 2025/2026 academic year and are not confirmed for 2026/2027."
    ],
    "answer": "The Erasmus+ grant is composed of a contribution to living costs and a contribution to travel costs, with a fewer-opportunities top-up that may be added in certain cases https://www.uni.lu/wp-content/uploads/sites/9/2025/07/08160616/Financement_Financial_-Erasmus_25-26_FR-EN.pdf (Last checked: 12.11.2026). Only students receiving a contribution to living costs are eligible for a travel allowance and a fewer-opportunities top-up https://www.uni.lu/wp-content/uploads/sites/9/2025/07/08160616/Financement_Financial_-Erasmus_25-26_FR-EN.pdf (Last checked: 12.11.2026).\n\nMonthly Grant (Contribution to Living Costs)\nThe monthly grant amount depends on the destination country group:\n- Group 1 (606 EUR per month): Austria, Belgium, Denmark, Finland, France, Germany, Iceland, Ireland, Italy, Liechtenstein, Netherlands, Norway, Sweden, and third countries not associated with the programme such as the United Kingdom and Switzerland https://www.uni.lu/wp-content/uploads/sites/9/2025/07/08160616/Financement_Financial_-Erasmus_25-26_FR-EN.pdf (Last checked: 12.11.2026). (Note: Student exchanges with Switzerland are generally funded by the Swiss institution under the Swiss-European Mobility Programme, but if they do not provide funding, it will be funded by Erasmus+ subject to an inter-institutional agreement) https://www.uni.lu/wp-content/uploads/sites/9/2025/07/08160616/Financement_Financial_-Erasmus_25-26_FR-EN.pdf (Last checked: 12.11.2026).\n- Group 2 (550 EUR per month): Cyprus, Czechia, Estonia, Greece, Latvia, Malta, Portugal, Slovakia, Slovenia, Spain https://www.uni.lu/wp-content/uploads/sites/9/2025/07/08160616/Financement_Financial_-Erasmus_25-26_FR-EN.pdf (Last checked: 12.11.2026).\n- Group 3 (550 EUR per month): Bulgaria, Croatia, Hungary, Lithuania, North Macedonia, Poland, Romania, Serbia, Turkey https://www.uni.lu/wp-content/uploads/sites/9/2025/07/08160616/Financement_Financial_-Erasmus_25-26_FR-EN.pdf (Last checked: 12.11.2026).\n- Local mobility under 100 km from the University of Luxembourg's registered office (such as Nancy, Metz, Longwy, Trier, Saarbrucken, Birkenfeld, Arlon, Libramont): 0 EUR https://www.uni.lu/wp-content/uploads/sites/9/2025/07/08160616/Financement_Financial_-Erasmus_25-26_FR-EN.pdf (Last checked: 12.11.2026).\n\nContribution to Travel Costs\nTravel contributions are determined by the distance between the home institution (the registered office of the University of Luxembourg) and the place of activity abroad, calculated using the European Commission's distance calculator:\n- Between 100 and 499 km: 211 EUR https://www.uni.lu/wp-content/uploads/sites/9/2025/07/08160616/Financement_Financial_-Erasmus_25-26_FR-EN.pdf (Last checked: 12.11.2026).\n- Between 500 and 1,999 km: 309 EUR https://www.uni.lu/wp-content/uploads/sites/9/2025/07/08160616/Financement_Financial_-Erasmus_25-26_FR-EN.pdf (Last checked: 12.11.2026).\n- Between 2,000 and 2,999 km: 395 EUR https://www.uni.lu/wp-content/uploads/sites/9/2025/07/08160616/Financement_Financial_-Erasmus_25-26_FR-EN.pdf (Last checked: 12.11.2026).\n- Between 3,000 and 3,999 km: 580 EUR https://www.uni.lu/wp-content/uploads/sites/9/2025/07/08160616/Financement_Financial_-Erasmus_25-26_FR-EN.pdf (Last checked: 12.11.2026).\n- Between 4,000 and 7,999 km: 1,188 EUR https://www.uni.lu/wp-content/uploads/sites/9/2025/07/08160616/Financement_Financial_-Erasmus_25-26_FR-EN.pdf (Last checked: 12.11.2026).\n- 8,000 km or more: 1,735 EUR https://www.uni.lu/wp-content/uploads/sites/9/2025/07/08160616/Financement_Financial_-Erasmus_25-26_FR-EN.pdf (Last checked: 12.11.2026).\nAdditionally, a maximum of two additional days of travel costs may be allocated (1 day for distances under 1000 km, 2 days for 1000 km or more) https://www.uni.lu/wp-content/uploads/sites/9/2025/07/08160616/Financement_Financial_-Erasmus_25-26_FR-EN.pdf (Last checked: 12.11.2026).\n\nFewer-Opportunities Top-Up\nThe \"fewer opportunities\" top-up provides 250 EUR per month and is available for students with a physical or mental disability, health problems (chronic or severe illness) incurring additional costs, a child or children taken along for the mobility period, or refugee status https://www.uni.lu/wp-content/uploads/sites/9/2025/07/08160616/Financement_Financial_-Erasmus_25-26_FR-EN.pdf (Last checked: 12.11.2026).\n\nRelation to the Duration of Mobility\nThe grant relates to mobility duration in the following ways:\n- Maximum duration caps: The grant is awarded for a maximum of 150 days for mobility in a country associated with the programme, and a maximum of 135 days for a country not associated with the programme https://www.uni.lu/wp-content/uploads/sites/9/2025/07/08160616/Financement_Financial_-Erasmus_25-26_FR-EN.pdf (Last checked: 12.11.2026).\n- Minimum duration requirement: The effective duration of the mobility must be at least 60 days. If the duration is less than 60 days, the full grant must be refunded https://www.uni.lu/wp-content/uploads/sites/9/2025/07/08160616/Financement_Financial_-Erasmus_25-26_FR-EN.pdf (Last checked: 12.11.2026).\n- Online and in-person periods: If the stay includes online activity periods, the grant is only awarded for the time actually spent abroad, which must be supported by proof of presence and confirmed by a certificate of completion from the host university https://www.uni.lu/wp-content/uploads/sites/9/2025/07/08160616/Financement_Financial_-Erasmus_25-26_FR-EN.pdf (Last checked: 12.11.2026).\n- Recalculation: The final grant amount is recalculated at the end of the mobility period based on the actual start and end dates indicated on the certificate of departure. If the actual duration is shorter than planned, the total scholarship amount is reduced; if it is longer, no additional scholarship is given https://www.uni.lu/wp-content/uploads/sites/9/2025/07/08160616/Financement_Financial_-Erasmus_25-26_FR-EN.pdf (Last checked: 12.11.2026), https://www.uni.lu/wp-content/uploads/sites/9/2024/10/FAQ-Erasmus-FR_DE_-EN_24-25.pdf (Last checked: 12.11.2026).\n\nRecommendation: Since funding details and administrative processes are managed by the Outgoing Mobility Office (BRI), if you have questions or need clarification regarding your specific mobility funding, it is recommended to contact the BRI at bri.outgoing@uni.lu.",
    "latency_ms": 5196.52


   3. Q19: API rate-limit error

    "question": "Can my Certificate of Departure be signed before my last examination?",
    "expected_key_points": [
      "The Certificate of Departure cannot be signed before the last examination.",
      "The signature date cannot precede the official end date of the mobility period.",
      "The certificate must be signed by an authorised representative of the host institution.",
      "The signed certificate must be uploaded as a PDF through the mobility portal."
    ],
    "answer": "ERROR: 429 RESOURCE_EXHAUSTED. {'error': {'code': 429, 'message': 'You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor your current usage, head to: https://ai.dev/rate-limit. \\n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 15, model: gemini-3.5-flash-lite, description: Generate content requests per minute limit exceeded on Free Tier. See https://aistudio.google.com/docs/rate-limits.\\nPlease retry in 405.319627ms.', 'status': 'RESOURCE_EXHAUSTED', 'details': [{'@type': 'type.googleapis.com/google.rpc.Help', 'links': [{'description': 'Learn more about Gemini API quotas', 'url': 'https://aistudio.google.com/docs/rate-limits'}]}, {'@type': 'type.googleapis.com/google.rpc.QuotaFailure', 'violations': [{'description': 'Generate content requests per minute limit exceeded on Free Tier. See https://aistudio.google.com/docs/rate-limits.', 'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_requests', 'quotaId': 'GenerateRequestsPerMinutePerProjectPerModel-FreeTier', 'quotaDimensions': {'location': 'global', 'model': 'gemini-3.5-flash-lite'}, 'quotaValue': '15'}]}, {'@type': 'type.googleapis.com/google.rpc.RetryInfo', 'retryDelay': '0s'}]}}",
    "latency_ms": 80.02



