                           Training corpus
                               SUK 1.0

    Citation, documentation, download, and licence available from
		   https://hdl.handle.net/11356/1747

This directory contains the CoNLL-U encoded corpus, converted from the
linguistically annotated TEI version of the corpus. The CoNLL-U files
have text metadata stored as comments. The CoNLL-U files are of two types:

- *.ud.conllu: UD-type CoNLL-U files: XPOS = MULTEXT-East/JOS MSD in
   English, the rest of annotations are standard UD

- *.jos.conllu: JOS-type CoNLL-U files: XPOS = MULTEXT-East/JOS MSD in
   Slovenian, UPOS is MULTEXT-East/JOS category, XPOS =
   MULTEXT-East/JOS MSD in Slovenian, FEATS = MULTEXT-East/JOS MSD
   features in Slovenian, HEAD = head token for JOS-SYN syntax, DEPREL
   = JOS-SYN relation name in Slovenian.

The MISC column contains NE annotations (where present in the
subcorpus) in IOB format and SpaceAfter=No for spacing. Note that
other types of annotations (PARSEME-VMWE, SRL, COREF) are not present
in the CoNLL-U format.

The XSLT stylesheet tei2conllu.xsl used to convert the TEI encoded corpus into CoNLL-U is also
included in this directory.
