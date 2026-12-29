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

AI-generated content is not accepted without review. The project team is responsible for checking analytical decisions, code outputs and conclusions. For the exploratory analysis and regression modelling, the Human Validation column lists checks to complete before submission.

---

## AI Usage Log

| Phase | Tool | Purpose | AI Support | Human Validation | Advantages | Limitations / Problems |
|---|---|---|---|---|---|---|
| Project concept | ChatGPT | Support in structuring the project concept | Helped structure the research question, study design, methodology and presentation content | Content was reviewed and adjusted by the project team based on the project requirements | Faster structuring and formulation of the project concept | Suggestions required manual verification and adaptation to the project requirements |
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
| Exploratory analysis | ChatGPT (Codex) | Describe traffic and weather | Structured the analysis, wrote and ran Python code, and drafted interpretations | Check sample sizes and selected summary statistics against the prepared data | Separated station-hours from unique weather hours | Counting weather values once per station would give some hours more weight |
| Visualisation | ChatGPT (Codex) | Show distributions and daily patterns | Created plots and added captions | Check axes, units and sample sizes | Density plots and hexagonal bins made patterns easier to see | Sampled scatterplots can miss rare observations |
| Correlation analysis | ChatGPT (Codex) | Measure weather associations | Calculated Pearson and Spearman correlations and nominal Pearson p-values | Recalculate selected coefficients and assess the test assumptions | Made it easier to compare signs and magnitudes | Shared weather and repeated measurements limit the interpretation of p-values |
| Geographical analysis | ChatGPT (Codex) | Link stations to statistical neighbourhoods | Retrieved boundary data, implemented the spatial join and created station maps | Check selected station locations and compare map values with the tables | Showed which neighbourhoods the sample covers | The initial download returned HTML. The city’s Web Feature Service supplied GeoJSON. Seven geometries needed repair. |
| Comparison of transport modes | ChatGPT (Codex) | Compare wet and dry hours | Matched hours across stations and calculated relative differences | Check the common hours and the weight given to each station | Prevented busy sites from dominating the average percentage difference | Restricting the sample to shared hours excludes some observations |
| Sensitivity analysis | ChatGPT (Codex) | Assess the influence of measurement quality and location | Repeated calculations without flagged days, capped high counts and compared two pedestrian sites | Verify the comparison period and the wet and dry means at both sites | Showed how the choice of location affects the conclusion | The second pedestrian site covers only part of 2024 in this comparison |
| Regression modelling and evaluation | Claude Opus 5.5 | Compare calendar and weather models | Assisted with model revisions, chronological evaluation and robustness checks | Verify the time split and compare test scores by mode | Helped assess the contribution of weather | The test covers existing stations and uses observed weather |
| Code simplification and validation | ChatGPT (Codex) | Make Notebook 4 easier to follow | Simplified formulas and plots, reran the notebook and compared all 13 result tables | Check the formulas and reproduce selected estimates | All 13 tables retained the same values | Matching outputs cannot rule out errors shared by both versions |
| Interpretation of results | ChatGPT (Codex) | Explain precipitation and site differences | Centred wet-hour precipitation at 1 mm, aligned the 5,830 shared hours and drafted the conclusions | Check the 1 mm comparison and both site estimates against the model output | Clarified how the results differ from Notebook 3 | The original indicator alone did not measure the average wet–dry difference |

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

### Reflection on Exploratory Data Analysis

ChatGPT (Codex) helped us write and run Python code.
It also suggested how to interpret the results.
We had to check both the interpretations and the data behind the maps.

All six Pearson tests returned nominal p-values below 0.001.
Yet the correlation between wind speed and bicycle counts was only 0.016.
A small p-value tells us little about the size of an association.
Consecutive hours may also be correlated.
Stations share the same weather data.
The standard tests may therefore underestimate uncertainty.

The choice of pedestrian station also changed the interpretation.
We compared 5,830 shared hours from February to September 2024.
During wet hours, mean counts were 47.1% lower at Cassiopeiasteg
and 4.5% lower at Limmatquai than during dry hours.
The average decrease across bicycle stations was 27.3%.

Using Cassiopeiasteg alone could lead us to conclude that walking
is more sensitive to precipitation than cycling.
Using Limmatquai alone would suggest the opposite.
We therefore report the pedestrian results by location.
We cannot generalise them to all of Zurich.

The location comparison also highlighted the need to check the map data.
The first download returned an HTML page instead of neighbourhood boundaries.
We retrieved the GeoJSON file through the city's Web Feature Service.
Seven neighbourhood geometries needed repair.
We compared the station assignments before and after the repairs.
All 29 stations remained in the same neighbourhoods.

### Reflection on Regression Modelling

AI helped us write and simplify the regression code in Notebook 4
and draft the conclusions. One issue became clear when we looked
at how the model represented precipitation.

The first draft described the wet-hour coefficient as the average
difference between wet and dry hours. The model also included the
amount of precipitation, so the coefficient compared a dry hour
with a hypothetical wet hour at 0 mm. By definition, every wet hour
in our data had more than 0 mm of precipitation.

We therefore centred the amount at 1 mm within wet hours. This gave
us a concrete comparison with a dry hour. Holding the other predictors
constant, the model estimated 24.4% fewer bicycle passages and 50.2%
fewer pedestrian passages at Cassiopeiasteg. Notebook 3 addressed a
different question by comparing all wet hours with all dry hours.

After AI helped simplify the code, all 13 result tables showed the
same values as before the simplification. This check confirmed that
the reported results were unchanged. It could not tell us whether
we had interpreted each coefficient correctly. The precipitation
example showed why we also need to check the wording of each
conclusion against the way we defined the model variables.
