# The running story, page by page. render.py copies this into STYLE.md ("Story so far" and "Canon").
# When you add or revise a page, add or update its beat here so the next page can build on it.

# Facts every page must agree with. Add to this list when a page establishes something new.
CANON = [
 "The cohort's project is the CLINIC SUPPLY NETWORK (also drawn as the \"CLINIC SUPPLY APP\" on screens): an affordable, shared, offline-first inventory app for rural clinics near the relief camp. It was chosen on the Solution brainstorming page (circled on the comparison board) and is the only project the cast works on.",
 "The app's modules: INVENTORY, DELIVERY SCHEDULING, REPORTING, ONBOARDING & DOCS. Feature teams (Refinement process): COMMUNICATION, DATA MANAGEMENT, SCHEDULING; structural teams handle shared guardrails.",
 "Maya is the student hero and narrator. Ben is the mentor/instructor and hands out tools and lessons. Jay is the teammate who over-reaches for cool tech and learns better (comic relief). Lina is the steady, organized teammate. Rosa is the community partner (NGO side). Nurse Grace runs the rural clinic and is the primary end user.",
 "The clinic's pains: supplies run out without warning, paper records get lost, weak or no cell signal, power outages, old low-end phones.",
 "Design choices already made in the story: offline-first, lightweight, sends when the signal returns, local language, anonymous IDs, minimal data, one-script setup, near-zero hosting cost.",
 "Examples that are not about the clinic (farmers, ride-share, literacy tracking, Samuel the farmer persona) are always CASE STUDY panels: sepia, tagged, and not part of the cast's story.",
 "Units and dates follow the lessons: SI units (kg) and ISO 8601 dates. Numbers shown on a page must add up.",
]

# One line per page: what happens to the cast on that page.
BEATS = {
 "cover": "Cover: Maya looks up at the six-stage engineering cycle over campus with the whole cast around her.",
 "home": "Home: the cohort sets off from campus toward the camp; Rosa frames the need; at the end the app is deployed at Nurse Grace's clinic (a flash-forward).",
 "solution-brainstorming": "Brainstorming: the cohort (12–50 engineers, ~10 hours a week each) filters ideas through the four pillars, compares example projects by infrastructure, deployment and community fit, picks the Clinic Supply Network with Nurse Grace, and uses AI to look for rivals, draft modules and estimate cost.",
 "solution-refinement": "Refinement: small teams pitch, related ideas merge, the Clinic Supply Network is chosen and the cohort reorganizes into feature and structural teams.",
 "checkpoints": "Checkpoints: the team sees the three sequence checkpoints ahead (solution definition, MVP deployment, enterprise deployment), plans a 3-week Framing block with mentor, peer and cohort feedback, and runs the working cycle: submit, review, respond and revise, pitch, select.",
 "cohort-repository": "Repositories: the cohort repository tracks the work; the solution repository holds code and scripts so the app deploys the same everywhere.",
 "introduction-to-framing": "Framing: Maya stops the tech talk and frames the problem from Nurse Grace's view; Jay's \"cool tech\" hammer is put down.",
 "problem-identification": "Problem identification: five whys at the clinic lead to the root cause (reporting ignores rural realities); Lina writes a problem statement.",
 "justification-defensibility": "Justification: the team weighs need, return, cost and risk and interviews Rosa as a friendly skeptic.",
 "customer-identification": "Customer identification: the team narrows to a primary customer, maps stakeholders, and lets a persona shape the design (offline-first, SMS).",
 "domain-definition": "Domain definition: Maya maps the domain with Rosa and a supply manager: entities, workflows, and a bounded context.",
 "evidence-gathering": "Evidence gathering: Maya turns Jay's hunch into a justified frame; the team gathers evidence five ways (interviews, surveys, artifacts and observation, secondary research, history and culture) and pairs Nurse Grace's story with the numbers.",
 "elevator-pitch": "Elevator pitch: in an elevator Maya pitches the app to an NGO director (problem, solution, value), ends with an ask and gets a meeting; Jay learns the three traps (feature dump, jargon, monotone).",
 "introduction-to-research": "Research intro: Maya lights up the unknowns; Jay builds small proofs of concept; AI helps but people check.",
 "previous-solutions": "Previous solutions: the team studies past attempts and picks \"just right\" technology, writing down why.",
 "constraint-identification": "Constraints: the team names technical, legal, ethical, social and historical constraints with Nurse Grace and a clinic elder, whose oral history turns into MOBILE-FIRST and NO ID COLLECTION, and plans a small pilot.",
 "data-collection": "Data collection: after a storm, the team standardizes two NGOs' delivery data and the app helps supply 18 clinics.",
}
