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

---

## Planned Future AI Use

AI may also be used for support in:

- debugging Python code
- reviewing data preparation steps
- checking SQL queries
- reviewing visualisations
- discussing statistical modelling choices
- reviewing regression diagnostics
- checking interpretations
- improving presentation structure
- reviewing final conclusions

All AI-assisted outputs will be critically reviewed before they are included in the final project.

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