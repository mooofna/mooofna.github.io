---
title: MuCoDi Chest CT
order: 2
featured: true
year: '2026'
kind: Bachelor thesis
context: Harvard University and MGH, 2026
summary: Six CT foundation models benchmarked on 81 clinical endpoints in 11 cohorts, with the two strongest distilled into 14 compact 3D models. A 25x smaller model stays within 0.2 AUROC points (MLP probe) and runs 26x faster on one CPU core, with a browser demo.
image: ../../assets/projects/radiology-thesis.jpg
imageAlt: The reading room of the MuCoDi Chest CT demo, a chest CT in coronal, sagittal, axial and 3D views next to the result of encoding it with the smallest student, TMIN, in 0.53 s on one CPU thread, against a projected 43.9 s for Pillar-0.
imageCredit: 'Scan: LIDC-IDRI-0001, The Cancer Imaging Archive, CC BY 3.0.'
demoHref: /mucodi-radiology/
transitionName: demo-mucodi-radiology
links:
  - { label: Open the demo, href: /mucodi-radiology/ }
  - {
      label: Thesis PDF,
      href: 'https://github.com/mooofna/mucodi-radiology/blob/main/docs/thesis/Heide_2026_Bachelor_Thesis.pdf'
    }
  - { label: Code, href: 'https://github.com/mooofna/mucodi-radiology' }
---

My Bachelor thesis, _On the Parameter-Performance Trade-Off of Radiology Foundation Models_, written at Harvard University and Massachusetts General Hospital (grade 1.0).

I benchmarked six published CT foundation models across 81 clinical endpoints in 11 cohorts and distilled the two strongest into 14 compact 3D models (0.04M to 44M parameters). An exact in-GPU memory bank of all 47k frozen teacher keys cut the distillation sweep (about 2,260 A100 GPU-hours) from 64 GPUs to a single 4-GPU node. With an MLP probe, a 3M-parameter student (25x smaller than its 79M teacher) stays within 0.2 AUROC points under patient-clustered bootstrap evaluation and runs 26x faster on one CPU core.

A browser demo runs all 14 models directly on the visitor's own CPU, with evaluation preprocessing ported to TypeScript, 2D and 3D feature-map inspection, and a live speed comparison against the teachers' single-core runtimes.
