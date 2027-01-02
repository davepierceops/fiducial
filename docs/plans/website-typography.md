# fiducial visual identity

## Color and layout

Dave chose **cutting mat green `#12674F`** in the design interview. The color recalls the self-healing mats Dave used for paste-up work.

- Use green for the masthead and major section breaks. Set the wordmark, headings and parallel rules on those bands in white.
- Keep the content below each band monochrome. Use type weight, spacing, labels and lines to distinguish information in prose, diagrams and annotations.
- Dave confirmed support for light and dark modes. Keep the green bands, white lettering and white rules identical in both. Use dark text and diagrams on a light background in light mode, and light text and diagrams on a dark background in dark mode.
- Use the [Beseler enlarger manual](https://www.jollinger.com/photo/cam-coll/manuals/enlargers/beseler/Beseler_23C_II.pdf) as a reference for the bands and the [CompuWriter manual](https://bitsavers.trailing-edge.com/pdf/compugraphic/CompuWriter/26402-001_Compugraphic_CompuWriter_Technical_Manual_197510.pdf) for illustrations that explain a mechanism.

## Typography and artwork

Dave selected **IBM Plex Mono** for technical material. Use it for code, file paths, permission values, test output, measurements and technical annotations in diagrams. The study used Regular.

Use Lato for headings, prose and explanatory captions. In a permissions diagram, set `0644` in IBM Plex Mono and “New read access” in Lato.

**Told by Dave in the wordmark design session** — “Let's go with Lato for the website.” Use lowercase `fiducial` with the fi ligature in branded typography. Keep the [registration mark](../../site/favicon.svg) as the icon and favicon. The wordmark and symbol should work together and independently.

Serve Lato Regular and Bold locally. Keep the name as ordinary text in prose. Check the ligature in the shipped web fonts at reading size.

**Told by Dave in the same session** — Use the monochrome artwork. The [wordmark](../../site/fiducial.svg) uses Outfit ExtraBold outlines with the registration mark replacing the dot over the second i. The [favicon](../../site/favicon.svg) is the registration mark alone. Both use one color throughout.

## Information density

Dave prefers the density of a technical manual. Keep headings compact and body text comfortable to read. Use extra space between topics and less space between related details. Keep each diagram, caption and explanation together, including when they stack on a narrow screen.

## Technical illustrations

Dave chose service-manual illustrations as a recurring part of the identity. Use a diagram when it makes a mechanism, relationship or change easier to understand. If a sentence or table explains it just as clearly, use that.

- Draw precise shapes with fine monochrome lines. Keep lines and labels legible at the smallest intended size in both modes.
- Label parts directly. When space is tight, use numbered callouts and leader lines to connect each part to its explanation.
- Use shading to convey information. The landing page uses a dotted line between Agents and Humans. Center the Chief of Staff between the two writers and use bidirectional arrows. The human responsibility is to resolve requirements and tradeoffs.

## Photography

Dave chose to reserve photographs for evidence or historical context. Use an original or archival image when it shows something the reader needs to see. Leave out stock photography, decorative images and atmospheric backgrounds.

## Current landing page audience

Dave identified the primary reader as someone preparing to interview him for a W-2 role after following a link from LinkedIn. Revisit the audience when Dave’s priorities change. Dave chose the spec review story from the August retros to illustrate his engineering judgment.

## Editorial voice

Dave wants the site to sound like him explaining fiducial to another engineer. Follow [Dave’s voice guide](../../.agents/skills/voice/SKILL.md). Use real examples, link to the evidence and say what the checks left unverified.

Dave built fiducial to understand the problem firsthand. He makes no claim to have built the best solution and will keep looking for better ways to do the work.

Dave worked on teams. Use “we” for the work, decisions and lessons the team shared. Reserve “I” for personal opinions and changes of mind. “We worked that way early in my career” is Dave’s example.

### What changed Dave’s mind

Dave said he would have made a joke about waterfall if someone had suggested spec-driven development three years earlier. He tried it with AI coding agents, iterated on the process and found it worked well.

In Dave’s experience, AI reduced the time he spent writing code and the effort of drafting and maintaining specifications, deriving acceptance criteria and tracing them to tests. That changed what he could afford to do on a project. He sees renewed value in familiar practices, including documenting user journeys and setting service level objectives. Present this as his experience. No benchmark was supplied.

### Why the first spec can be wrong

Dave recalls waterfall projects where months or even a year could pass between a spec ready for implementation and the first user acceptance test. People often discover what they want by using the software. The long wait put pressure on them to get the first spec right before they had that experience.

Dave still wants a spec thorough enough to build against. He expects to revise it after people try the result. When the whole cycle gets shorter, an iteration can cover a larger piece of working software while still getting feedback early enough to change course.

### What writing the tests taught me

Dave says the test writer kept finding ambiguities and contradictions in the spec. Routing each question through him stretched out the feedback cycle before implementation even began. He had the Chief of Staff mediate between the spec writer and test designer. Each can question the other’s work while retaining responsibility for their own edits. Decisions about unresolved user intent still come to Dave.

The [decision log](../../decisions/log.md) records developing the spec and tests together before approval (DEC-000360) and separate editing responsibilities (DEC-000440). [R1473](../../rules/R1473.md) gives the stopping condition in both directions. Every testable claim has a test, and every test asserts something the spec says. Users can still discover that the agreed behavior is wrong for them.

### Early draft from the interview

The [website](../../site/index.html) carries the revised copy. This excerpt records the earlier wording.

> I built fiducial to understand a problem. When an AI agent writes code and the tests pass, how do I know it built what I asked for?
>
> I don’t know whether fiducial is the best way to answer that question. I’ll keep looking. If I find a better way, I’ll use it. If I don’t, I may be using fiducial for the rest of my life.

## Interview history

**Told by Dave during the design interview** — Aim for a page whose date is hard to guess. Preserve the polish of the existing site. Explore 1970s technical documentation as a way to express continuity with established verification practices. A reader should understand the evidence without recognizing the historical reference. The palette was settled later in the interview.

**Told by Dave** — The cooler reference study came closer, but neither initial palette landed. Explore the phototypesetting and darkroom equipment literature Dave remembers from working in the 1980s.

**References under consideration** — [CompuWriter maintenance illustrations](https://bitsavers.trailing-edge.com/pdf/compugraphic/CompuWriter/26402-001_Compugraphic_CompuWriter_Technical_Manual_197510.pdf), [Linotype’s 1977 Drupa issue](https://www.klingspor-museum.de/KlingsporKuenstler/Schriftgiessereien/Linotype/Linotype-Post%20Drupa-Ausgabe%201977.pdf) and the [Beseler 23CII-XL manual](https://www.jollinger.com/photo/cam-coll/manuals/enlargers/beseler/Beseler_23C_II.pdf).

**Told by Dave in the follow-up** — Use the Beseler-inspired header and section breaks with white lettering and parallel rules. Keep the technical content monochrome, including diagrams and annotations. Drop the type specimen book direction. Explore greens inspired by self-healing cutting mats from the paste-up table. The next study settled the hue.

**Study options** — Cutting mat green `#12674F`, bottle green `#103E31` and industrial green `#486255`. Dave selected cutting mat green.
