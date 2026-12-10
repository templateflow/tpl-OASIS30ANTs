# OASIS30 - Generated with ANTs for MICCAI 2012

A T1-weighted average of the head of the 35 OASIS-1 scans, of 30 adults, used by the MICCAI 2012
Grand Challenge and Workshop on Multi-Atlas Labeling (Landman & Warfield, 2012), with brain masks, a
brain probability map, six tissue priors and two tissue label images. Brian Avants and Nicholas
Tustison built it with ANTs (Advanced Normalization Tools) and distribute it as `Oasis.zip` (folder
`MICCAI2012-Multi-Atlas-Challenge-Data/`) in their figshare record "ANTs/ANTsR Brain Templates"
(https://doi.org/10.6084/m9.figshare.915436.v2), for use with ANTs and ANTsR. ANTsPyNet
(https://github.com/ANTsX/ANTsPyNet) downloads the same T1w as its "oasis" template. The sister
template in TemplateFlow is NKI, from the same record. Until TemplateFlow 2.0, the name of this
template said "MICCAI 2016", which no source supports.

## Participants

The scans come from OASIS-1 (Marcus et al., 2007), "a cross-sectional collection of 416 subjects
aged 18 to 96", all right-handed, with 3 or 4 T1-weighted scans per session, and a reliability data
set of "20 nondemented subjects imaged on a subsequent visit within 90 days of their initial
session" (https://sites.wustl.edu/oasisbrains/home/oasis-1/). The MICCAI 2012 challenge used 35 of
its scans, labelled by hand by Neuromorphometrics with the brainCOLOR protocol: 15 as atlases and
20 for testing (Wang & Yushkevich, 2013). The figshare record lists them with age and sex, 15
"Training" and 20 "Testing" scans, among which five subjects appear twice ("1st scan", "2nd scan").
The 30 subjects, 20 women and 10 men, were 18 to 90 years old (median 25, mean 34.3).

`tpl-OASIS30ANTs_participants.tsv` (formerly `template_sample.tsv`, one row per scan) has a row per
subject, with the OASIS-1 identifier, age, sex, and `images`, the number of the template's images of
the subject: 2 for the five subjects with two images in the template, from both their OASIS-1
sessions (MR1 and MR2). The figshare list gives OAS1_0379 and OAS1_0395 as F for their first scan
and M for their second; the OASIS-1 subject spreadsheet
(https://sites.wustl.edu/oasisbrains/files/2024/04/oasis_cross-sectional-5708aa0a98d82080.xlsx),
linked from the OASIS-1 page, gives F for both sessions, and so does the table. The second sessions
of all five are in the OASIS-1 reliability set
(https://sites.wustl.edu/oasisbrains/files/2024/04/oasis_cross-sectional-reliability-063c8642b909ee76.xlsx).

Neuromorphometrics' page on the challenge data
(http://www.neuromorphometrics.com/2012_MICCAI_Challenge_Data.html) gives another count, "30
manually labeled MRI brain scans, 25 unique subjects, 5 subjects scanned twice"; as it adds that the
labels have since been corrected, it may describe a later release. The sources do not say which
OASIS-1 image of each session (one of its scans, or an image OASIS derived from them) the challenge
distributed, nor the scanner and sequence, for which Marcus et al. (2007) is the reference.

## Methods

The LaTeX sources of the manuscript of Tustison et al. (2014), in Nicholas Tustison's GitHub
repository https://github.com/ntustison/KapowskiChronicles, explain in a paragraph commented out of
the text why the template was built: its first and last authors were asked to provide the
challenge's "canonical" registrations between all pairs of scans, and produced them through an
optimal template, to which all scans were warped, built "from the combined 35 testing and training
OASIS data" (presumably with both scans of the five subjects that have two images in the template).
The same template served for the OASIS data of their evaluation of cortical thickness. The rest of
this section also follows those LaTeX sources.

It was built with the symmetric group normalization of ANTs (SyGN; Avants et al., 2010, 2011a),
which alternates between estimating the average and registering each image to it; another version
of the manuscript in the same repository names the script, `antsMultivariateTemplateConstruction.sh`.
No source gives the ANTs version or its parameters. The brain probability map was propagated to the
template by registration of the T1-weighted templates, from a map the sources do not identify.

As for every template of that evaluation, a labelled subset of the MICCAI 2012 scans, which the
sources do not clearly identify, was registered to the template and fused with joint label fusion
(Wang et al., 2013); the resulting labels were condensed to six classes, CSF, cortical gray matter,
white matter, deep gray matter, brainstem and cerebellum, whose binary masks, smoothed with a
Gaussian kernel one voxel wide, are the priors. The CSF prior was augmented with the CSF posterior
of the Atropos segmentation of the template (Avants et al., 2011b), for the extracerebral CSF that
the labels did not describe, then subtracted from the other five priors, which were limited to the
range 0 to 1. The priors come from the folder `Priors2/` of `Oasis.zip`, dated 2014-01-08, after the
other files (2013-12-13); an example call in the manuscript sources names `Priors/`, and no source
says what changed.

The two label images are the authors' `T_template0_glm_6labelsJointFusion` (`desc-tissues6_dseg`)
and `T_template0_glm_4labelsJointFusion` (`desc-tissues4_dseg`); no source describes them further.
The six classes are 1 CSF, 2 cortical gray matter, 3 subcortical gray matter, 4 white matter,
5 brainstem and 6 cerebellum (`tpl-OASIS30ANTs_desc-tissues6_dseg.tsv`, whose `mapping` column gives
their BIDS common labels): labels 3 and 4 swap the order of the priors, as the priors confirm (each
label has its highest mean probability, 0.59 to 0.94, in the matching prior). The four-class image
has labels 1 to 4 only: the brainstem and cerebellum of the six-class image are background in it,
and elsewhere the two images agree in all but about 2,500 voxels. Unlike the NKI template, this one
has no image of the many fused labels and no brain probability map without the cerebellum.

No source relates the coordinates to a standard space: they are those of the authors' files, whose
origin lies just beyond a corner of the grid, outside the head (x from -215 to 0 mm, y from -293 to
-3 mm, z from -255 to 0 mm); the centroid of the brain mask is at (-109.9, -158.0, -119.4) mm.

## Files

The files come from `Oasis.zip` (the same file in versions 1 and 2 of the figshare record).
TemplateFlow's copies, uploaded in October 2018, are in RAS orientation on the authors' world grid
and hold the authors' values, except the two label images, stored as uint8 with a scale factor
(`scl_slope` 4/255 and 6/255): they read up to 0.012 off the labels, and truncating them moved
labels (in the six-class image, CSF to background and brainstem to white matter). In December 2026
they were written again from `Oasis.zip`, as int16 with the authors' integers and without scaling
(`scripts/restore_labels.py`), and all 14 images got NIfTI sform and qform codes 5 (template)
instead of 2 (aligned) (`scripts/set_xform_codes.py`); the other 12 images keep their data bit for
bit (see `CHANGES`). TemplateFlow 2.0 renames `desc-4_dseg` and `desc-6_dseg` to
`desc-tissues4_dseg` and `desc-tissues6_dseg`, and `label-SCGM_probseg` to `label-SGM_probseg`.

| Files | Content |
|---|---|
| `res-1` `T1w` | The template, at 1 mm (216 × 291 × 256 voxels) |
| `res-1` `desc-brain_T1w` | The template, brain only (the authors' `T_template0_BrainCerebellum`) |
| `res-1` `desc-brain_mask` | Brain mask, cerebellum included |
| `res-1` `label-brain_probseg` | Brain probability map, cerebellum included |
| `res-1` `desc-BrainCerebellumExtraction_mask`, `desc-BrainCerebellumRegistration_mask` | Larger masks (5.9 and 4.4 million voxels, against 1.3 million in the brain mask), which no source describes |
| `res-1` `label-{CSF,CGM,WM,SGM,BS,CBM}_probseg` | The six tissue priors |
| `res-1` `desc-tissues6_dseg`, `desc-tissues4_dseg` | Six and four tissue classes (above) |

## License

The template is distributed under CC BY 4.0 (`CC-BY-4.0`, in `LICENSE`), the license of the
authors' figshare record (its OAI-PMH and DataCite records; figshare's API gives none). The record's
description, since its version 2 (2018), adds that the MICCAI 2012 challenge data, whose scans the
template averages, are "released under the Creative Commons Attribution-NonCommercial license (CC
BY-NC) with no end date", without a version. The scans come from OASIS, whose data use terms
(https://sites.wustl.edu/oasisbrains/) provide its data "for non-commercial, academic research
purposes only" and ask that presentations of results derived from OASIS data acknowledge them, for
OASIS-1 with the following and a citation of Marcus et al. (2007):

> Acknowledgments: “Data were provided [in part] by OASIS [insert appropriate OASIS source info]”
>
> OASIS-1: Cross-Sectional: Principal Investigators: D. Marcus, R, Buckner, J, Csernansky J. Morris; P50 AG05681, P01 AG03991, P01 AG026276, R01 AG021910, P20 MH071616, U24 RR021382

No source says how these terms bear on the template.

## References

- Avants BB, Yushkevich P, Pluta J, Minkoff D, Korczykowski M, Detre J, Gee JC (2010). The optimal
  template effect in hippocampus studies of diseased populations. NeuroImage 49(3):2457-2466.
  https://doi.org/10.1016/j.neuroimage.2009.09.062
- Avants BB, Tustison NJ, Song G, Cook PA, Klein A, Gee JC (2011a). A reproducible evaluation of
  ANTs similarity metric performance in brain image registration. NeuroImage 54(3):2033-2044.
  https://doi.org/10.1016/j.neuroimage.2010.09.025
- Avants BB, Tustison NJ, Wu J, Cook PA, Gee JC (2011b). An open source multivariate framework for
  n-tissue segmentation with evaluation on public data. Neuroinformatics 9(4):381-400.
  https://doi.org/10.1007/s12021-011-9109-y
- Avants B, Tustison N (2018). ANTs/ANTsR Brain Templates (v2) [Data set]. figshare.
  https://doi.org/10.6084/m9.figshare.915436.v2
- Landman B, Warfield S (2012). MICCAI 2012 workshop on multi-atlas labeling. In: MICCAI Grand
  Challenge and Workshop on Multi-Atlas Labeling. Nice, France: CreateSpace Independent Publishing
  Platform.
- Marcus DS, Wang TH, Parker J, Csernansky JG, Morris JC, Buckner RL (2007). Open Access Series of
  Imaging Studies (OASIS): cross-sectional MRI data in young, middle aged, nondemented, and demented
  older adults. J Cogn Neurosci 19(9):1498-1507. https://doi.org/10.1162/jocn.2007.19.9.1498
- Tustison NJ, Cook PA, Klein A, Song G, Das SR, Duda JT, Kandel BM, van Strien N, Stone JR, Gee JC,
  Avants BB (2014). Large-scale evaluation of ANTs and FreeSurfer cortical thickness measurements.
  NeuroImage 99:166-179. https://doi.org/10.1016/j.neuroimage.2014.05.044
- Wang H, Suh JW, Das SR, Pluta JB, Craige C, Yushkevich PA (2013). Multi-atlas segmentation with
  joint label fusion. IEEE Trans Pattern Anal Mach Intell 35(3):611-623.
  https://doi.org/10.1109/TPAMI.2012.143
- Wang H, Yushkevich PA (2013). Multi-atlas segmentation with joint label fusion and corrective
  learning: an open source implementation. Front Neuroinform 7:27.
  https://doi.org/10.3389/fninf.2013.00027
