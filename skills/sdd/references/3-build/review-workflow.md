# Review The Build

The steps of ../../SKILL.md § Review The Build, run by a session that did not write the code. It is reader and fixer at once: Review A Stage hands a subagent's findings back to their author, but a build's author has already handed over.

1. Run `<build_reviewer>`'s workflow for reviewing your own branch against a local spec, passing the spec folder as its spec_folder and `3-build/review.md` under a Build Review heading as its review_file. It owns the checks and the test-coverage file, and reads the Build Notes as the author's notes.
2. Verify each finding against the code before acting on it. Fix the real ones in the code, reject the wrong ones with the reason, and park any that needs a design change or a decision only the user can make, writing it to `2-design/decisions.md`.
3. One round is the review. Do not run the reviewer again unless the user asks.
4. Run the repo's gate after the last fix. A fix that breaks it is not done.
5. Record the review in the Build Review section of `3-build/review.md` and the Build row of `index.md`, per [../review-notes-format.md](../review-notes-format.md). Every finding ends fixed, rejected or parked; none is left open. Leave the Build Notes as the builder wrote them.
6. Report the verdict, what the review found, what you fixed, rejected or parked, and the end-to-end checks in `1-requirements/acceptance-criteria.md` left for the user. Do not end the stage without this report.
7. The build is ready unless a finding is parked or a fix could not be made. Then the stage stops at the report until the user settles what is left.
