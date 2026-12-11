# Preview a deck

The export measures text size, overflow and contrast; look at the renders for what it cannot judge.

1. `--keep-renders` replaces `<out>/renders/` with `sNN-K.png`, one 1920×1080 headless Chrome screenshot per click step K of slide N, the last step in its final state (animations off, `<aside>` notes hidden), each with its own Chrome profile so no render repeats another. Review the last step of each slide; check the earlier ones only for a reveal.
2. Read the `contact-NN.png` sheets the same option writes (four final slides each, 1920×1080). An agent without image input hands the sheets to the user to review, rather than skipping this step.
3. Judge what no script measures: an empty half-slide (scale content up to fill ~70 %), a chart's highlighted point off the real crossing, SVG labels under 24 px, a layout that reads badly.
