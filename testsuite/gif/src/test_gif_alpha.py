#!/usr/bin/env python

# Copyright Contributors to the OpenImageIO project.
# SPDX-License-Identifier: Apache-2.0
# https://github.com/AcademySoftwareFoundation/OpenImageIO

from __future__ import annotations

import OpenImageIO as oiio


# frames.gif is written by run.py: 4 frames, each a different solid color.
# GIF subimages are always read as 4-channel RGBA, so the alpha channel must
# be channel 3 (not nchannels, which is out of range) on every one of them.
input = oiio.ImageInput.open ("frames.gif")
s = 0
while input.seek_subimage (s, 0) :
    spec = input.spec()
    print ("subimage", s, "nchannels:", spec.nchannels,
           "channels:", ",".join (spec.channelnames),
           "alpha_channel:", spec.alpha_channel)
    s += 1
input.close()
print ("Done.")
