# Classical CV (OpenCV + Tesseract) over a local vision LLM

The natural alternative to OpenCV+Tesseract for chart extraction is a local
open-weights vision model (Qwen2.5-VL, MiniCPM-V, LLaVA via Ollama). Picked
classical CV because the output is a small fixed schema of numbers where
**hallucinated digits are a silent, undetectable failure** — VLMs read charts
fluently but mis-read individual bar heights without flagging it, and there is
no axis-derived ground truth to cross-check against without rebuilding the CV
pipeline anyway. Classical CV is brittle to phone-photo noise but every value
is traceable to a measured pixel and an OCR'd tick, which makes failures
visible and tunable. Cost of reversing: rewriting the pipeline as VLM prompts —
not catastrophic, but enough that the choice is worth recording so future-me
doesn't quietly swap one for the other when tuning gets painful.
