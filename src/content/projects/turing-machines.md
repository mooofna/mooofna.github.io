---
title: Turing machines
order: 4
featured: true
year: '2026'
kind: Interactive essay
context: Rust and WebAssembly
summary: A Turing machine simulator and busy beaver search in Rust compiled to WebAssembly. It re-derives BB(4) by deciding all 858,909 four-state machines in tree normal form, matching the Coq-verified bbchallenge enumeration.
image: ../../assets/projects/turing-machines.png
imageAlt: The start page of the Turing machines site, with the five-state busy beaver champion drawn as a space-time diagram and its 47,176,870 steps and 4,098 ones measured in the browser.
demoHref: /turing-machines/
transitionName: demo-turing-machines
links:
  - { label: Open the site, href: /turing-machines/ }
  - { label: Code, href: 'https://github.com/mooofna/turing-machines' }
---

This project began in 2024 as an exercise in Theoretische Informatik und Logik at TU Dresden and was rewritten in 2026 as a five-crate Rust workspace. It simulates machines with one to three tapes, parses the course notation, and runs the 47,176,870 steps of the five-state busy beaver champion in 0.3 ms using chain steps on a run-length encoded tape.

Ports of the deciders from the Coq proof of BB(5) decide all 858,909 four-state machines in tree normal form, agreeing node by node with the Coq-verified enumeration. Compiled to WebAssembly, the site leads in six interactive chapters from Turing's 1936 paper to open problems such as Antihydra.
