%global tl_name tokstools
%global tl_revision 78736

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.2
Release:	%{tl_revision}.1
Summary:	Tools for manipulating tokens
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/generic/tokstools
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/tokstools.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/tokstools.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package is still in the experimental stage. Therefore, its behavior
is not guaranteed to match the description in the manual, and bugs of
varying severity may occur. Additionally, some features, as well as
their syntax, may be subject to change. It requires any modern engine
that supports etex primitives and can therefore be used with either TeX
or LaTeX. The tokstools package provides tools for manipulating tokens
and implements "PEG"-style grammars in TeX. Predefined elementary
patterns can be combined to form grammars that search for matches within
tokens. Two categories of macros are provided: those operating on
individual tokens (\toksdo, \tokscount, and \printtoks); those operating
on tokens that have matched a grammar (\ifpegmatch, \pegcount, and
\pegreplace)

