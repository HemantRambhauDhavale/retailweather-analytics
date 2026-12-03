# Source reconciliation

The full supplied 30-page report contains executable Python in Topic 15 (project pages 16–18). Its appendix is the canonical numeric-store, 2023 holdout experiment. The exact generator and model settings were transcribed and reorganized. The source CSV was not directly uploaded; regenerated values and reported output were compared.

| Source | Protocol / status |
| --- | --- |
| Full report (PDF/DOCX) | 1,560 weekly rows; 2023 holdout; linear RMSE 4,403.59; random forest RMSE 4,622.57; final 26-week baseline MAE 1,491.45. Reproduced. Its embedded older daily presentation is not a result source. |
| A1 poster | Same weekly panel; linear RMSE 4,404; forest RMSE 4,629 (slightly different from appendix); 32-week baseline MAE 1,456, reproduced by changing horizon. |
| Standalone 8-page report (PDF/DOCX) | Same weekly panel; date-based 80/20 split and categorical store; linear RMSE 4,605 reported. Exact separate model configuration not supplied; not claimed as reproduced. |
| Original classroom presentation (PDF/PPTX) | Separate 2,953 clean daily observations; random forest R² 0.910 reported. Original daily raw CSV and complete generator absent; not independently reproduced. |

The public report, presentation and poster use the reproduced full-report experiment. The extension adds seasonal features and a matched store/calendar baseline, explicitly labeled separate. The seven original academic artifacts remain unchanged in the local `academic-originals-private/` archive inside the extracted project folder, excluded from Git by `.gitignore`. Never upload it through the browser.

The public `competition-poster-original-redacted.pdf` is a copy of the supplied A1 poster, with only the three enrollment identifiers removed. Original vector design, team credits and historical values are retained. It is an archive, not the canonical result table. The original classroom photo was retrieved from the prior report's Appendix B (see credits); the older daily experiment remains distinct.
