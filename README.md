# UniGuideAI

Digital Transformation – Semester Project 2026/2027

University of Luxembourg

**Team members:** Ruben Miranda Lopes, Nelson Costa Alves, Rayan Essifi

**Repository:** https://github.com/miranda-ruben/Digital-Information

## 1. What It Does

UniGuideAI is an AI-powered administrative assistant designed to help University of Luxembourg students with Erasmus mobility, free mover and other adminstrative procedures. Students can ask their respective questions and receive answers based on official university documents.

The application provides source citations, last-checked dates and warnings about potentially outdated information. It aims to simplify administrative procedures and reduce the time students spend searching for information.

## 2. Users and Value Proposition

**Users:** University of Luxembourg students participating in Erasmus mobility programmes.

**Customers:** Universities, particularly international relations and student administration departments.

**Value proposition:** UniGuideAI provides students with centralised administrative guidance based on official university information, unlike manually searching through different websites and documents. It also aims to reduce repetitive enquiries directed at university administration.

## 3. How to Run UniGuideAI

**Requirements:** Python 3.10 or newer, an internet connection and a Google Gemini API key.

1. Clone the repository and open the project folder:
   - `git clone https://github.com/miranda-ruben/Digital-Information.git`
   - `cd Digital-Information`

2. Install the required dependencies:
   - `pip install -r requirements.txt`

3. Copy `.env.example` to `.env` and insert your Gemini API key.

4. Start the application:
   - `python app.py`

5. Open http://127.0.0.1:5000 in your browser.

### Example Questions

- Which students are eligible for the Erasmus mobility grant?
- Can my Certificate of Departure be signed before my last examination?
- What documents are required for an Erasmus exchange?

## 4. Architecture


## 5. AI Components

### Technologies

- Python
- Flask
- HTML
- JavaScript
- Google Gemini API

### AI Model

Gemini 3.5 Flash-Lite (`gemini-3.5-flash-lite`).

### Prompt Engineering

The AI instructions are defined in `prompt.py`. They instruct the model to answer using official university information, provide approved citations, identify potentially outdated information and refuse unsupported questions.

### Data Sources

The application uses 27 official University of Luxembourg documents stored in `university_sources/`.

Each document includes its official URL and last-checked date.

### Information Retrieval

The application uses keyword-based document selection to identify the most relevant sources before generating an answer.

### Validation and Error Handling

- Refusal when no relevant source is found.
- Rejection of unapproved source URLs.
- Handling of API rate limits and temporary service failures.
- Clear error messages for users.

## 6. Evaluation

### Evaluation Method

The application was evaluated using 20 Erasmus-related questions containing 92 expected key points.

An automated scoring script uses Gemini to assess whether each expected key point is present in the generated answer.

The results of the initial and improved versions were compared. Key-point coverage measures answer completeness and does not guarantee factual accuracy.

### Evaluation Results

## Evaluation Results (Before → After)
   Evaluation questions: 20 → 20
   Successful API requests: 85% → 100%
   Key points covered: 72/92 → 75/92
   Overall key-point coverage: 78.3% → 81.5%
   Average score per question: 74.8% → 81.2%
   Questions with zero points: 3 → 2
   API rate-limit errors: 3 → 0

Overall key-point coverage improved by 3.2 percentage points. No API rate-limit errors occurred during the updated experiment.

## Evaluation Results (Baseline vs App)
   Evaluation questions: 20 vs 20
   Key points covered: 45/92 vs 66/92
   Overall key-point coverage: 48.9% vs 71.7%
   Questions with zero points: 5 vs 3
### Three Failure Cases

1. Q17: Fabricated source URL.
2. Q11: Missing academic-year warning.
3. Q19: API rate-limit error.

[Original questions and answers can be found in PROJECT_LOG simplified.md]

### Run the Automated Tests

- `pip install -r requirements-dev.txt`
- `python -m pytest`

They check that:
- no matching source gives the refusal, and Gemini is not called;
- an answer citing a link that is not approved is rejected;
- Gemini errors (429, 503, others) give a clear message, no internal details;
- the right pages are selected and every source file has a URL and valid date;
- only the question and the selected pages are sent to Gemini;
- debug mode is off and a broken request returns 400;
- the scoring script counts correctly.

### Run the Key-Point Evaluation

- `python experiment.py`
- `python score_key_points.py experiment_results.json`
- `python score_key_points.py evaluation_before.json experiment_results.json`

The expected answers are stored in `expected_answers.json`.

## 7. Limitations, Risks, Privacy and Ethics

### Known Limitations

- Limited retrieval precision due to keyword-based document selection.
- No independent deadline validation.
- Citation URL validation does not guarantee factual correctness.
- Free-tier API rate limits.
- AI-based evaluation scores may vary between experiments.

### Privacy, Risks and Ethics


## 8. Business Case

### Customer and Users
User: University of Luxembourg Students
Customer: particularly international relations and student administration departments of University of Luxembourg

### Market Size
The initial Market size is the University of Luxembourg, it could be further expanded to every University participating in Erasmus+.

### Business Model
UniGuideAI follows a B2B subscription model. Universities pay a monthly subscription to provide students with free access to the application.

### Pricing
### Unit Economics
### Fixed Costs and Break-Even

### Cold Start
UniGuideAI requires official university documents to provide relevant administrative information. The University of Luxembourg provides the initial content base. Additional universities would require their own administrative documents to be collected, organised and regularly updated.

### Competition
ChatGPT: Also an AI but not specified for university adminstration.
University Websites: More time consuming to search manually.
Adminstration offices: Could experience some delay, not reachable 24/7.

### Go-to-Market
It would start with sending emails to every student, advertised on the University Website.

### Risks
- API availability
- Gemini pricing could vary
- Outdated Information

### 9. AI Tools Used by the Team
## 10. Who Did What