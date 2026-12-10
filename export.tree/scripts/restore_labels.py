"""Copy a tpl-OASIS30ANTs segmentation with the integer labels of the ANTs OASIS template.

The OASIS-30 template of the ANTs project (figshare, Oasis.zip) gives its joint-fusion label
images as float32 integers: T_template0_glm_4labelsJointFusion.nii.gz (labels 1 to 4) and
T_template0_glm_6labelsJointFusion.nii.gz (labels 1 to 6). The TemplateFlow copies (desc-4_dseg
and desc-6_dseg) were stored as uint8 with a scale factor (scl_slope 4/255 and 6/255), so they
read up to 0.012 off the labels, and truncation moves labels (2 to 1 and 3 to 2, or 1 to 0 and
5 to 4).

This script reads the ANTs file in RAS orientation, checks that it lies on the grid of the
TemplateFlow file and holds integers, and writes them with the TemplateFlow header: segmentations
(*_dseg) as int16 and masks (*_mask) as uint8, without scaling (scl_slope and scl_inter 0), with
sform and qform codes 5 (template).

Usage: python restore_labels.py ANTS_FILE TEMPLATEFLOW_FILE OUT_FILE
"""

import gzip
import struct
import sys

import nibabel as nb
import numpy as np

src, current, out = sys.argv[1:4]
# suffix -> (NIfTI datatype, bitpix, numpy type)
kinds = {'_dseg.nii.gz': (4, 16, '<i2'), '_mask.nii.gz': (2, 8, '<u1')}
kind = next((v for k, v in kinds.items() if current.endswith(k)), None)
if kind is None:
    raise SystemExit(f'{current}: neither a segmentation (_dseg) nor a mask (_mask)')
datatype, bitpix, code = kind

up, tf = nb.as_closest_canonical(nb.load(src)), nb.load(current)
if up.shape != tf.shape or not np.allclose(up.affine, tf.affine, rtol=0, atol=1e-4):
    raise SystemExit(f'{src}: not on the grid of {current}')
x = up.get_fdata(dtype=np.float64)
info = np.iinfo(code)
if not np.array_equal(x, np.rint(x)) or x.min() < info.min or x.max() > info.max:
    raise SystemExit(f'{src}: values that {np.dtype(code).name} does not hold')

with gzip.open(current, 'rb') as f:
    raw = f.read()
if struct.unpack('<i', raw[:4])[0] != 348 or raw[344:348] != b'n+1\0':
    raise SystemExit(f'{current}: not a little-endian single-file NIfTI-1 image')
header = bytearray(raw[: int(struct.unpack('<f', raw[108:112])[0])])
header[70:74] = struct.pack('<hh', datatype, bitpix)
header[112:120] = struct.pack('<ff', 0.0, 0.0)
header[252:256] = struct.pack('<hh', 5, 5)
with open(out, 'wb') as f, gzip.GzipFile(filename='', mode='wb', fileobj=f, mtime=0) as g:
    g.write(bytes(header) + x.astype(code).tobytes(order='F'))
