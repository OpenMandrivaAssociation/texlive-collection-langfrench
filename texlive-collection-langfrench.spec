%global tl_name collection-langfrench
%global tl_revision 72499

Name:		texlive-%{tl_name}
Version:	%{tl_revision}
Release:	1
Summary:	French
Group:		Publishing
URL:		https://www.ctan.org/pkg/collection-langfrench
License:	LPPL
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/collection-langfrench.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
BuildRequires:	texlive-tlpkg
%texlive_base_requires
Requires:	texlive(aeguill)
Requires:	texlive(annee-scolaire)
Requires:	texlive(apprendre-a-programmer-en-tex)
Requires:	texlive(apprends-latex)
Requires:	texlive(babel-basque)
Requires:	texlive(babel-french)
Requires:	texlive(basque-book)
Requires:	texlive(basque-date)
Requires:	texlive(bib-fr)
Requires:	texlive(bibleref-french)
Requires:	texlive(booktabs-fr)
Requires:	texlive(cahierprof)
Requires:	texlive(collection-basic)
Requires:	texlive(couleurs-fr)
Requires:	texlive(droit-fr)
Requires:	texlive(e-french)
Requires:	texlive(epslatex-fr)
Requires:	texlive(expose-expl3-dunkerque-2019)
Requires:	texlive(facture)
Requires:	texlive(faq-fr)
Requires:	texlive(faq-fr-gutenberg)
Requires:	texlive(formation-latex-ul)
Requires:	texlive(frenchmath)
Requires:	texlive(frletter)
Requires:	texlive(frpseudocode)
Requires:	texlive(hyphen-basque)
Requires:	texlive(hyphen-french)
Requires:	texlive(impatient-fr)
Requires:	texlive(impnattypo)
Requires:	texlive(l2tabu-french)
Requires:	texlive(latex2e-help-texinfo-fr)
Requires:	texlive(letgut)
Requires:	texlive(lshort-french)
Requires:	texlive(mafr)
Requires:	texlive(matapli)
Requires:	texlive(panneauxroute)
Requires:	texlive(profcollege)
Requires:	texlive(proflabo)
Requires:	texlive(proflycee)
Requires:	texlive(profsio)
Requires:	texlive(tabvar)
Requires:	texlive(tdsfrmath)
Requires:	texlive(texlive-fr)
Requires:	texlive(translation-array-fr)
Requires:	texlive(translation-dcolumn-fr)
Requires:	texlive(translation-natbib-fr)
Requires:	texlive(translation-tabbing-fr)
Requires:	texlive(variations)
Requires:	texlive(visualfaq-fr)
Requires:	texlive(visualtikz)
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
Support for French and Basque.

