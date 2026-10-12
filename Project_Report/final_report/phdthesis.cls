\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{phdthesis}[2026/09/01 Capstone Dissertation Style - UFTB]

\newcommand{\@typesizeopt}{11pt}
\DeclareOption{10pt}{\renewcommand{\@typesizeopt}{10pt}}
\DeclareOption{11pt}{\renewcommand{\@typesizeopt}{11pt}}
\DeclareOption{12pt}{\renewcommand{\@typesizeopt}{12pt}}

\newcommand{\@papersizeopt}{a4paper}
\DeclareOption{a4paper}{\renewcommand{\@papersizeopt}{a4paper}}
\DeclareOption*{\PassOptionsToClass{\CurrentOption}{book}}
\ProcessOptions\relax

\LoadClass[\@papersizeopt,\@typesizeopt]{book}

\RequirePackage{geometry}
\geometry{
  a4paper,
  left=25mm,
  right=20mm,
  top=25mm,
  bottom=25mm,
  headheight=15pt,
  footskip=15mm
}

\renewcommand{\baselinestretch}{1.32}

% Custom chapter headers
\newlength{\@spacebeforechapterhead}
\setlength{\@spacebeforechapterhead}{15pt}
\newlength{\@spaceinchapterhead}
\setlength{\@spaceinchapterhead}{4pt}
\newlength{\@spaceafterchapterhead}
\setlength{\@spaceafterchapterhead}{30pt}

\renewcommand{\@makechapterhead}[1]{{%
   \vspace*{\@spacebeforechapterhead}%
   \parindent 0pt \Large\bfseries
   \ifnum \c@secnumdepth >\m@ne
      \if@mainmatter
         \@chapapp\enspace\thechapter
      \fi
   \fi
   \interlinepenalty\@M
   \vspace*{\@spaceinchapterhead}%
   \hrule height 1.5pt
   \vspace*{\@spaceinchapterhead}%
   {\hfill \LARGE \bfseries #1}%
   \mbox{}\par
   \vspace*{\@spaceafterchapterhead}
}}

\renewcommand{\@makeschapterhead}[1]{{%
   \vspace*{\@spacebeforechapterhead}%
   \parindent 0pt \Large\bfseries
   \phantom{\@chapapp}%
   \interlinepenalty\@M
   \vspace*{\@spaceinchapterhead}%
   \hrule height 1.5pt
   \vspace*{\@spaceinchapterhead}%
   {\hfill \LARGE \bfseries #1}%
   \mbox{}\par
   \vspace*{\@spaceafterchapterhead}
}}

\endinput
