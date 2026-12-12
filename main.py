#!/usr/bin/python3
# -*- coding: UTF-8 -*-
import os
import sys

# from pyutilities_simple.logit import pv, po, pe
from src.image_view_annotate import ImgViewAnoteApp


def main():
    proj_path = os.path.dirname(os.path.abspath(__file__))
    if getattr(sys, "frozen", False):
        proj_path = os.path.dirname(os.path.abspath(sys.executable))
    win_xml = os.path.join(proj_path, "resources", "window.xml")
    my_app = ImgViewAnoteApp(proj_path, win_xml)

    # kick off the app
    my_app.go()


if __name__ == "__main__":
    main()
