# Tool-Call Reliability Bench

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24339821.svg)](https://doi.org/10.5281/zenodo.24339821)
[![tests](https://github.com/MHKhan50/tool-call-reliability-bench/actions/workflows/tests.yml/badge.svg)](https://github.com/MHKhan50/tool-call-reliability-bench/actions/workflows/tests.yml)

An agent that books the right appointment four times out of five is not safe to leave unattended. This repository measures **pass^k**, the chance that all k attempts at the same task are correct, for small open-weight models run locally on eight physiotherapy-clinic tool calls requested in **English** and in **Roman Urdu**.

**Paper:** *Right Once, Wrong Next Time: Repeated-Trial Reliability of Small Local Models on Roman Urdu Clinic Tool Calls*, November 2026 ([`tool-call-reliability-paper/`](tool-call-reliability-paper/)).

## Main results (320 calls)

| Model | Language | pass^5, five wordings | pass^5, five samples |
|---|---|---|---|
| llama3.1:8b | English | 87.5 | 87.5 |
| llama3.1:8b | Roman Urdu | 37.5 | 37.5 |
| qwen2.5:3b | English | 75.0 | 75.0 |
| qwen2.5:3b | Roman Urdu | 12.5 | 25.0 |

67 of the 73 failed calls (91.8%) were valid against the tool schema: the format was right and a value was wrong, mostly times, amounts and numbers written as words in Roman Urdu.

![pass^k by model](tool-call-reliability-paper/figures/fig_passk.png)

![Failures by task](tool-call-reliability-paper/figures/fig_fail_tasks.png)

![Self-correction](tool-call-self-correction/results/self_correction.png)

## Layout

| Folder | What it is |
|---|---|
| [`tool-call-self-correction/`](tool-call-self-correction/) | The 8 clinic tools, their schemas and ground truth, and a pilot of a validator-feedback loop |
| [`tool-call-consistency/`](tool-call-consistency/) | Four extra wordings per request, the 320-call run and the pass^k analysis |
| [`tool-call-reliability-paper/`](tool-call-reliability-paper/) | LaTeX source and PDF of the paper |

Each folder has its own README with the exact commands. Runs use [Ollama](https://ollama.com) locally; tests run without a model:

```bash
cd tool-call-consistency && python3 -m pytest -q
```

## Data

All requests are invented. No patient data were used.

## Limitations

- Eight tasks is a pilot: one task is 12.5 percentage points, and the bootstrap intervals are wide.
- The requests and rewordings were written by the author and are not a sample of real clinic messages; other Roman Urdu spellings may behave differently.
- Each call is a single turn, whereas τ-bench scores full conversations.
- Scoring is exact match after light normalisation, so a correct paraphrase of a free-text field counts as wrong.
- Ollama seeds make runs repeatable on one machine but not necessarily across versions or hardware. The validator pilot used one model and 16 calls.
- One physiotherapist, a co-author, reviewed the requests and rewordings after the runs; a wider panel of clinic staff may judge them differently.

## Datasets, models and demos

- Dataset (Kaggle): <https://www.kaggle.com/datasets/muzammalhussain11/roman-urdu-clinic-tool-calls-llm-pilot>
- Dataset (Hugging Face): <https://huggingface.co/datasets/MHkhan50/roman-urdu-clinic-tool-calls>

## Citation

```bibtex
@misc{hussain2026toolcall,
  author    = {Hussain, Muzammal and Khalid, Maryam},
  title     = {{Right Once, Wrong Next Time: Repeated-Trial Reliability of Small Local Models on Roman Urdu Clinic Tool Calls}},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24515451},
  url       = {https://doi.org/10.5281/zenodo.24515451}
}
```

Software (code, notebooks, results): [doi:10.5281/zenodo.24339821](https://doi.org/10.5281/zenodo.24339821).

See [`CITATION.cff`](CITATION.cff). Code is released under the MIT licence.

## Data licence

Data: CC BY 4.0 ([`DATA_LICENSE.txt`](DATA_LICENSE.txt)); the same licence is used on the Kaggle dataset. Code: MIT.

## Authors

**Muzammal Hussain**

Software engineer, data scientist and AI researcher based in Glasgow, United Kingdom (ORCID: [0009-0001-2570-5686](https://orcid.org/0009-0001-2570-5686)).

**Maryam Khalid**
