import json
import re

with open("crossref_metadata_recovered.json") as f:
    crossref = json.load(f)

with open("Paper/06_Manuscript/references.bib.bak") as f:
    bib_text = f.read()

def latex_escape(s):
    if not s:
        return s
    replacements = [
        ("\u0131", "{\\i}"),
        ("\u0130", "{\\.I}"),
        ("\u00c7", "{\\c{C}}"),
        ("\u00e7", "{\\c{c}}"),
        ("\u00fc", '{\\"u}'),
        ("\u00dc", '{\\"U}'),
        ("\u00f6", '{\\"o}'),
        ("\u00d6", '{\\"O}'),
        ("\u015f", "{\\c{s}}"),
        ("\u015e", "{\\c{S}}"),
        ("\u00e3", "{\\~a}"),
        ("\u00c3", "{\\~A}"),
        ("\u00e9", "{\\'e}"),
        ("\u00c9", "{\\'E}"),
        ("\u00e1", "{\\'a}"),
        ("\u00c1", "{\\'A}"),
        ("\u00ed", "{\\'{\\i}}"),
        ("\u00cd", "{\\'I}"),
        ("\u00f3", "{\\'o}"),
        ("\u00d3", "{\\'O}"),
        ("\u00fa", "{\\'u}"),
        ("\u00da", "{\\'U}"),
        ("\u0107", "{\\'c}"),
        ("\u0106", "{\\'C}"),
        ("\u010d", "{\\v{c}}"),
        ("\u010c", "{\\v{C}}"),
        ("\u017e", "{\\v{z}}"),
        ("\u017d", "{\\v{Z}}"),
        ("\u0161", "{\\v{s}}"),
        ("\u0160", "{\\v{S}}"),
        ("\u00e8", "{\\`e}"),
        ("\u00e0", "{\\`a}"),
        ("\u00f4", "{\\^o}"),
        ("\u00ea", "{\\^e}"),
        ("\u00ee", "{\\^{\\i}}"),
        ("\u00fb", "{\\^u}"),
        ("\u00e4", '{\\"a}'),
        ("\u00eb", '{\\"e}'),
        ("\u00ef", '{\\"{\\i}}'),
        ("\u2013", "--"),
        ("\u2014", "---")
    ]
    for orig, rep in replacements:
        s = s.replace(orig, rep)
    return s

# Pattern to match each bibtex entry
entry_pattern = re.compile(r"@(\w+)\s*\{\s*([^,]+)\s*,\s*\n(.*?)\n\}", re.DOTALL)

updated_entries = []
count_updated = 0

for m in entry_pattern.finditer(bib_text):
    etype = m.group(1).strip()
    key = m.group(2).strip()
    body = m.group(3)
    
    if key in crossref:
        cdata = crossref[key]
        authors = latex_escape(cdata["authors"])
        vol = str(cdata["volume"]) if cdata.get("volume") is not None else None
        issue = str(cdata["issue"]) if cdata.get("issue") is not None else None
        page = str(cdata["page"]) if cdata.get("page") is not None else None
        
        # 1. Update author line cleanly via multiline match
        body = re.sub(r"^\s*author\s*=.*?,?\s*$", lambda x: f"  author       = {{{authors}}},", body, flags=re.MULTILINE)
        
        # 2. Update/add volume
        if vol:
            if re.search(r"^\s*volume\s*=", body, flags=re.MULTILINE):
                body = re.sub(r"^\s*volume\s*=.*?,?\s*$", lambda x: f"  volume       = {{{vol}}},", body, flags=re.MULTILINE)
            else:
                body = body + f",\n  volume       = {{{vol}}}"
        
        # 3. Update/add number/issue
        if issue:
            if re.search(r"^\s*number\s*=", body, flags=re.MULTILINE):
                body = re.sub(r"^\s*number\s*=.*?,?\s*$", lambda x: f"  number       = {{{issue}}},", body, flags=re.MULTILINE)
            else:
                body = body + f",\n  number       = {{{issue}}}"
                
        # 4. Update/add pages
        if page:
            if re.search(r"^\s*pages\s*=", body, flags=re.MULTILINE):
                body = re.sub(r"^\s*pages\s*=.*?,?\s*$", lambda x: f"  pages        = {{{page}}},", body, flags=re.MULTILINE)
            else:
                body = body + f",\n  pages        = {{{page}}}"
                
        # 5. Remove redundant url if doi is present
        if re.search(r"^\s*doi\s*=", body, flags=re.MULTILINE):
            body = re.sub(r"^\s*url\s*=.*?,?\s*$\n?", "", body, flags=re.MULTILINE)
            
        count_updated += 1
        
    # Clean up trailing comma issues
    lines = [l.rstrip() for l in body.splitlines() if l.strip()]
    for i in range(len(lines)):
        if i < len(lines) - 1 and not lines[i].endswith(","):
            lines[i] += ","
        elif i == len(lines) - 1 and lines[i].endswith(","):
            lines[i] = lines[i][:-1]
    cleaned_body = "\n".join(lines)
    
    updated_entries.append(f"@{etype}{{{key},\n{cleaned_body}\n}}")

foundational_bib = """
% =============================================================================
% FOUNDATIONAL ALGORITHMS, STANDARDS, AND METHODOLOGICAL REFERENCES
% =============================================================================

@article{lundberg2020local,
  author       = {Lundberg, Scott M. and Erion, Gabriel and Chen, Hugh and DeGrave, Alex and Prutkin, Jordan M. and Nair, Balamurali and Katz, Ronit and Himmelfarb, Jonathan and Bansal, Nisha and Lee, Su-In},
  title        = {{From local explanations to global understanding with explainable AI for trees}},
  journal      = {{Nature Machine Intelligence}},
  year         = {2020},
  volume       = {2},
  number       = {1},
  pages        = {56--67},
  publisher    = {{Nature Publishing Group}},
  doi          = {10.1038/s42256-019-0138-9}
}

@inproceedings{lundberg2017unified,
  author       = {Lundberg, Scott M. and Lee, Su-In},
  title        = {{A Unified Approach to Interpreting Model Predictions}},
  booktitle    = {{Advances in Neural Information Processing Systems (NeurIPS 2017)}},
  volume       = {30},
  pages        = {4765--4774},
  year         = {2017}
}

@incollection{shapley1953value,
  author       = {Shapley, Lloyd S.},
  title        = {{A Value for $n$-Person Games}},
  booktitle    = {{Contributions to the Theory of Games, Volume II}},
  editor       = {Kuhn, H. W. and Tucker, A. W.},
  series       = {{Annals of Mathematics Studies}},
  volume       = {28},
  pages        = {307--317},
  year         = {1953},
  publisher    = {{Princeton University Press}},
  address      = {Princeton, NJ}
}

@article{breiman2001random,
  author       = {Breiman, Leo},
  title        = {{Random Forests}},
  journal      = {{Machine Learning}},
  year         = {2001},
  volume       = {45},
  number       = {1},
  pages        = {5--32},
  publisher    = {{Springer}},
  doi          = {10.1023/A:1010933404324}
}

@inproceedings{chen2016xgboost,
  author       = {Chen, Tianqi and Guestrin, Carlos},
  title        = {{XGBoost: A Scalable Tree Boosting System}},
  booktitle    = {{Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining}},
  pages        = {785--794},
  year         = {2016},
  publisher    = {{ACM}},
  doi          = {10.1145/2939672.2939785}
}

@inproceedings{drucker1997support,
  author       = {Drucker, Harris and Burges, Christopher J. C. and Kaufman, Linda and Smola, Alex and Vapnik, Vladimir},
  title        = {{Support Vector Regression Machines}},
  booktitle    = {{Advances in Neural Information Processing Systems (NeurIPS 1996)}},
  volume       = {9},
  pages        = {155--161},
  year         = {1997},
  publisher    = {{MIT Press}}
}

@book{duffie2013solar,
  author       = {Duffie, John A. and Beckman, William A.},
  title        = {{Solar Engineering of Thermal Processes}},
  edition      = {4th},
  publisher    = {{John Wiley \\& Sons}},
  address      = {Hoboken, NJ},
  year         = {2013}
}

@misc{ul1008_standard,
  author       = {{Underwriters Laboratories}},
  title        = {{UL 1008: Standard for Transfer Switch Equipment}},
  howpublished = {{Underwriters Laboratories Standard for Safety}},
  edition      = {8th},
  address      = {Northbrook, IL},
  year         = {2014}
}

@misc{ieee1547_standard,
  author       = {{IEEE Standards Coordinating Committee 21}},
  title        = {{IEEE Std 1547-2018: IEEE Standard for Interconnection and Interoperability of Distributed Energy Resources with Associated Electric Power Systems Interfaces}},
  howpublished = {{IEEE Standards Association}},
  year         = {2018},
  doi          = {10.1109/IEEESTD.2018.8332112}
}

@misc{iec60038_standard,
  author       = {{International Electrotechnical Commission}},
  title        = {{IEC 60038:2011: IEC Standard Voltages}},
  howpublished = {{IEC International Standard}},
  edition      = {7.0},
  address      = {Geneva, Switzerland},
  year         = {2011}
}

@article{pedregosa2011scikit,
  author       = {Pedregosa, Fabian and Varoquaux, Ga{\"e}l and Gramfort, Alexandre and Michel, Vincent and Thirion, Bertrand and Grisel, Olivier and Blondel, Mathieu and Prettenhofer, Peter and Weiss, Ron and Dubourg, Vincent and Vanderplas, Jake and Passos, Alexandre and Cournapeau, David and Brucher, Matthieu and Perrot, Matthieu and Duchesnay, {\'E}douard},
  title        = {{Scikit-learn: Machine Learning in Python}},
  journal      = {{Journal of Machine Learning Research}},
  volume       = {12},
  pages        = {2825--2830},
  year         = {2011}
}

@book{barry2020freertos,
  author       = {Barry, Richard},
  title        = {{Mastering the FreeRTOS Real Time Kernel: A Practical Guide}},
  publisher    = {{Real Time Engineers Ltd.}},
  year         = {2020}
}
"""

new_bib_content = "\n\n".join(updated_entries) + "\n\n" + foundational_bib.strip() + "\n"

with open("Paper/06_Manuscript/references.bib", "w") as out:
    out.write(new_bib_content)

print(f"Successfully generated updated references.bib with {len(updated_entries) + 12} entries (updated {count_updated} from Crossref)!")
