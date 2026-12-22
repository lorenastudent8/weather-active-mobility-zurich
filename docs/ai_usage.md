# AI Usage Documentation

This document records how generative AI tools were used during the Data Analytics project.

The purpose is to ensure transparency, reproducibility and critical reflection on AI-assisted work.

## Documentation Principles

For each relevant use of AI, the following aspects are documented:

- AI tool
- purpose
- generated support
- human validation
- advantages
- limitations
- incorrect or unsuccessful suggestions

AI-generated content is not accepted without review. All important analytical decisions, code outputs, interpretations and conclusions are manually checked by the project team.

---

## AI Usage Log

| Phase | Tool | Purpose | AI Support | Human Validation | Advantages | Limitations / Problems |
|---|---|---|---|---|---|---|
| Project concept | ChatGPT | Support in structuring the project concept | Helped structure the research question, study design, methodology and presentation content | Content was reviewed and adjusted by the project team based on the project requirements | Faster structuring and formulation of the project concept | Suggestions required manual verification and adaptation to the module requirements |
| Repository setup | ChatGPT | Support in creating a reproducible project structure | Suggested folder structure, notebook structure, `.gitignore`, dependencies and README structure | Commands and files were executed and checked manually in GitHub Codespaces | Reduced setup time and supported consistent documentation | Some terminal commands required manual correction because multiline input was not entered correctly |
| Environment setup | ChatGPT | Support in defining the Python environment | Suggested relevant Python packages for data collection, preparation, EDA and modelling | Package installation and imports were tested manually in the Codespace | Helped create a reproducible environment | Package compatibility still required technical verification |
| Documentation | ChatGPT | Support in preparing project documentation | Helped structure the README and AI usage documentation | All project-specific information was manually reviewed | Improved consistency and completeness of documentation | AI-generated wording may require simplification or project-specific adjustment |
| Mobility data collection | ChatGPT | Develop Python code to retrieve and inspect traffic data | Suggested methods for downloading annual CSV files and examining their structure | We checked column names, sample sizes and annual observation counts | Helped automate data collection and identify differences in measurement availability | The initial sampling approach returned fewer than 5,000 observations. We adjusted the CSV reading method and verified the sample sizes again |
| Data quality assessment | ChatGPT | Investigate duplicate timestamps and differences in station coverage | Suggested checks for repeated timestamps, missing measurements and monthly coverage | We examined the affected dates and stations and compared the findings with the official data documentation | Helped identify potential sources of bias before modelling | Repeated timestamps required further investigation because they were related to daylight saving time changes |
| Station metadata | ChatGPT | Retrieve geographical information and validate station identifiers | Suggested accessing the geographical data service and matching station metadata with traffic counts | We downloaded the official metadata manually and verified that all 29 observed stations were matched successfully | Supported the preparation of geographical analysis and data integration | The suggested WFS request failed due to a connection timeout. We used the official downloadable ZIP archive instead |
| Weather data collection | ChatGPT | Retrieve historical weather data through the Open-Meteo API | Assisted with API parameters, data retrieval and validation checks | We verified measurement units, timestamps, missing values and the expected 17,568 hourly observations | Helped automate data retrieval and document the API request | Time zone differences and the definition of hourly precipitation required additional consideration before data integration |
| Data collection | Copilot SDK in VS Code | Support in implementing a reproducible download and validation workflow | Created `src/data_collection.py` for Zurich mobility and Open-Meteo weather downloads, CSV combination and basic quality checks | Download URLs, data columns, files and validation results were checked manually against the source data | Reduced setup time and enabled a repeatable collection workflow | Downloaded data and source updates require continued manual and automated verification |
| Data preparation | ChatGPT | Prepare and clean traffic measurements | Assisted with Python code for handling missing values, directional counts and daylight saving time | We compared the calculated traffic counts with the original measurements and checked the number of excluded observations | Helped structure the cleaning process | Missing values required station-specific interpretation because counting stations differ in their measurement configuration |
| Data integration | ChatGPT | Combine traffic, weather and station data | Suggested hourly aggregation, timestamp alignment and pandas merge operations | We verified matching rates, observation counts and total passages before and after integration | Supported consistent integration of the three datasets | The definition of hourly precipitation required a separate timestamp adjustment |
| Database implementation | ChatGPT | Create a relational SQLite database and execute SQL queries from Python | Assisted with table design, primary and foreign keys, data insertion and SQL queries | We checked the database in SQLiteStudio and compared SQL results with pandas calculations | Helped identify inconsistencies and verify database integrity | Correct SQL results alone could not establish the reliability of the underlying measurements |
| Extended data quality assessment | ChatGPT | Investigate unusual traffic counts and review station selection | Suggested examining zero counts, consecutive unusual days and revised station coverage | We examined the original 15-minute measurements and compared the initial and revised samples | Helped identify potentially unreliable measurement periods | The initial coverage criterion alone was insufficient to identify unusual measurement patterns |
| Code review and data export | ChatGPT | Simplify notebook code and validate exported datasets | Assisted with reducing repetitive code, revising explanations and implementing Parquet export checks | We restarted the kernel, executed all 43 code cells and verified the exported values and data types | Improved readability and reproducibility | Code changes required a complete test run to verify that the results remained consistent |

---

## Planned Future AI Use

For the remaining project phases, we may use AI to support:

- exploratory data analysis and visualisation
- correlation analysis and statistical testing
- regression modelling and model evaluation
- interpretation of results and limitations
- preparation of the final presentation and video

We will review the generated suggestions and compare them
with our own calculations and the methods covered in the module.

---

## Critical Reflection

AI can provide useful support for coding, structuring analytical workflows and explaining statistical methods.

However, AI can also:

- generate incorrect code
- suggest inappropriate statistical methods
- overlook data-quality problems
- misinterpret results
- produce plausible but incorrect explanations
- make assumptions that are not supported by the data

For this reason, AI is used as a supporting tool rather than as an autonomous analytical decision-maker.

The project team remains responsible for all methodological decisions, code execution, validation, interpretation and final conclusions.

### Reflection on Data Collection

During data collection, ChatGPT helped us develop Python
code for retrieving and inspecting large datasets.

One practical limitation became apparent when the initial
sampling approach returned fewer observations than expected.
We identified the discrepancy by checking the sample sizes
and adjusted the reading method accordingly.

Another difficulty concerned the retrieval of geographical
metadata. The suggested web service could not be reached
from our Codespace. We therefore downloaded the official
dataset manually and imported it directly from the ZIP archive.

The investigation of repeated timestamps also demonstrated
the importance of understanding the data source. Removing
duplicate timestamps without further examination could have
discarded valid traffic observations during the autumn clock
change.

These experiences showed us that checking the output of
AI-generated code is as important as checking whether the
code runs successfully. Understanding the measurement
process and the structure of the data remains essential
for making appropriate analytical decisions.

### Reflection on Data Preparation and Integration

During data preparation, ChatGPT supported us with Python
and SQL code, particularly when combining datasets with
different temporal resolutions.

One important finding emerged when we compared annual
traffic volumes using SQL. Although the pedestrian station
at Limmatquai initially met our 95% coverage requirement,
it recorded zero passages in 98.56% of observed hours
in 2025.

We checked the original measurements and found that these
unusual values were already present in the source data.
This led us to reconsider our initial station selection.

After the additional quality assessment, the number of
selected stations decreased from 18 to 16. The resulting
sample contains only one pedestrian counting station,
which limits the geographical interpretation of our results.

This experience showed us that a high percentage of
available measurements does not necessarily indicate
reliable data. AI helped us develop additional checks,
but we had to assess the findings in the context of our
research question and discuss the consequences of excluding
individual stations.