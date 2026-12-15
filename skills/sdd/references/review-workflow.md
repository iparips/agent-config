# Review A Stage

The steps of ../SKILL.md § Review A Stage, the one review each stage gets. Its author never runs it, since they read what they meant, not what is written. Requirements and design are read cold by a reviewer in a subagent, a build by a review session of its own, which Build's handover starts.

1. Read [review-notes-format.md](review-notes-format.md), which owns the shape every finding is written in, then run the reviewer.
   - Requirements or design: start a reviewer in a subagent with [review-prompt.md](review-prompt.md), its placeholders filled and nothing else added.
   - Build, where this session wrote it: hand over per ../SKILL.md § Rules, and stop here.
   - Build, in its review session: run the `<build_reviewer>` workflow, passing the spec folder as its spec_folder and `3-build/review.md` under a Build Review heading as its review_file, with the review notes' finding shape as the one that file defines. It writes the findings and the test-coverage file, and reads the Build Notes as the author's notes.
2. Verify each finding before acting on it, since a reviewer's mistakes come back as confident as its findings. Fix the real ones, in the spec or, for a build, the code. Park any that only the user can settle as a blocking decision in the stage's `decisions.md`, or, for a build, its build spec's decisions file.
3. One round is the review. Do not run the reviewer again unless the user asks. Where a fix changed the spec's shape enough to want a second read, recommend one in the report and say why.
4. For a build, run the repo's gate after the last fix. A fix that breaks it is not done.
5. Record each finding's outcome in the stage folder's `review.md` and the status table in `index.md`, per the review notes format. Every finding ends fixed, rejected or parked; none is left open.
6. For a build, commit the fixes and the spec files this session wrote, in one commit, so the report leaves a clean checkout.
7. Report the verdict, what the review found, and what you fixed, rejected or parked; for a build, also the checks in `1-requirements/acceptance-criteria.md` left for the user. Do not end a stage without this report.
8. Once the fixes are in, the stage is ready unless a finding is parked for the user or a fix could not be made. Then the stage stops at the report: no next stage and no handover until the user settles what is left.
