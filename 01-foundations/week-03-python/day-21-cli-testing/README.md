# Day 21 Guide

Guide for building and testing the sre tools and its various test cases

##  Week 3 Final Architecture

```
                CLI
                 │
              argparse
                 │
                 ↓
               main
              /    \
             ↓      ↓
         validation health logic
             │      │
             └──┬───┘
                ↓
          CommandRunner
                ↓
           subprocess
                ↓
          Linux / tools

                +

             logging

                +

              pytest
                ↓
       automated verification

```

