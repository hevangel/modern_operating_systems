# Modern Operating Systems — independent study guide

Original undergraduate study notes, aligned by topic with Andrew S. Tanenbaum and Herbert Bos, *Modern Operating Systems*, 5th edition (Pearson, 2022; copyright 2023). This is an independent companion, not a reproduction, complete section-by-section reconstruction, or official replacement for the textbook.

## Read online

After Pages is enabled: https://hevangel.github.io/modern_operating_systems/

Alternatively run `python -m http.server 8000` from the repository root, open http://localhost:8000, or read the Markdown directly on GitHub. The viewer uses pinned CDN libraries and needs internet access for those libraries. Navigation, full-text search across chapters, rendered Markdown, highlighted code, local SVG diagrams and deep links are included.

## Contents

- [Kernel boundaries and hardware](chapters/01.md)
- [Execution, scheduling and communication](chapters/02.md)
- [Address translation and memory pressure](chapters/03.md)
- [Naming, storage and crash consistency](chapters/04.md)
- [Device interaction and asynchronous I/O](chapters/05.md)
- [Resource dependencies and liveness](chapters/06.md)
- [Isolation from virtual machines to containers](chapters/07.md)
- [Scaling across cores and machines](chapters/08.md)
- [Protection and security engineering](chapters/09.md)
- [Unix, Linux and Android in practice](chapters/10.md)
- [Windows NT architecture and interfaces](chapters/11.md)
- [Designing and measuring an OS](chapters/12.md)
- [Further reading and exam synthesis](chapters/13.md)
- [Historical: multimedia scheduling](chapters/b01.md)
- [Historical: optical media and display controllers](chapters/b02.md)
- [Historical: Windows Vista and Windows 8.1](chapters/b03.md)
- [Historical: segmented memory and Multics](chapters/b04.md)

## Study workflow

Read a chapter, predict the result of each experiment, run it and attempt the checkpoint without looking at the answer. These are introductory notes; exact textbook subsection coverage and complete exam coverage are not claimed.

Run `python tests/check_examples.py` to execute Python examples in isolated subprocesses with timeouts. The examples are simulations or user-space illustrations, not production kernel implementations. 

## Publish

GitHub repository → Settings → Pages → Build and deployment → Deploy from a branch → main / (root) → Save. The connector does not configure Pages. No build step is required. The site includes .nojekyll.

## References

- [Pearson 5th edition](https://www.pearson.com/en-ca/subject-catalog/p/modern-operating-systems/P200000003295/9780137618859)
- [Pearson 4th edition changes](https://www.pearson.com/en-gb/subject-catalog/p/Tanenbaum-Modern-Operating-Systems-Global-Edition-4th-Edition/P200000005537?view=educator)
- [InformIT 4th edition](https://www.informit.com/store/modern-operating-systems-9780133591620)
- [OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/)
- [MIT xv6](https://github.com/mit-pdos/xv6-riscv)
- [Linux kernel documentation](https://docs.kernel.org/)
- [Windows developer documentation](https://learn.microsoft.com/en-us/windows/)

Historical notes distinguish removal, relocation, replacement and reduced emphasis. They are not an exhaustive audit of every previous edition. The original repository license is retained.
