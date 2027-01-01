"""Manager-worker execution and the concurrent subagent limit (see DECISIONS.md 2026-11-29)."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
WF = ROOT / 'skills/andino-workflow'


def read(path):
    return path.read_text(encoding='utf-8')


def flat(text):
    return ' '.join(text.split())


def body(text):
    parts = text.split('\n---\n', 1)
    return parts[1].lstrip('\n') if text.startswith('---\n') and len(parts) == 2 else text


def with_executor(rel):
    """plan-execution text plus the executor file it loads for manager-worker."""
    folder = WF / 'skills/plan-execution'
    return flat(read(folder / rel) + ' ' + read(folder / 'resources/executor.md'))


class PhraseCase(unittest.TestCase):
    def has(self, phrase, text, where=''):
        self.assertTrue(phrase in text, f'{phrase!r} missing in {where}')

    def lacks(self, phrase, text, where=''):
        self.assertFalse(phrase in text, f'{phrase!r} still in {where}')


class ConcurrencyLimit(PhraseCase):
    def test_delegation_states_default_raise_and_total(self):
        for rel in ('SKILL.md', 'GUIDE.md', 'resources/contract.md'):
            text = flat(read(WF / 'skills/delegation' / rel))
            with self.subTest(rel=rel):
                self.has('3 agents run at once by default', text.replace('subagents', 'agents'), rel)
                self.has('up to 5', text, rel)
                self.has('envelope lists', text, rel)
        contract = flat(read(WF / 'skills/delegation/resources/contract.md'))
        self.has("not the run's total", contract, 'contract.md')
        self.has('at most 5', contract, 'contract.md')
        self.has('holds the 3-agent limit', contract, 'contract.md')

    def test_council_waves(self):
        skill = flat(read(ROOT / 'skills/council/SKILL.md'))
        self.has('3 advisors, 2 advisors, 3 reviewers', skill, 'council SKILL.md')
        self.has('two waves: 5 advisors, then 3 reviewers', skill, 'council SKILL.md')


class DelegationManagerWorker(PhraseCase):
    D = WF / 'skills/delegation'

    def test_cost_gate_weighs_tier_price(self):
        for rel in ('SKILL.md', 'GUIDE.md'):
            text = flat(read(self.D / rel))
            self.has('manager-worker', text, rel)
            self.has("times the tier's price", text, rel)
            self.has('independent of the author', text, rel)

    def test_lane_continuation(self):
        self.has('the next task of its lane', flat(read(self.D / 'resources/contract.md')), 'contract.md')
        self.has('one worker per lane task', flat(read(self.D / 'SKILL.md')), 'SKILL.md')

    def test_usage_stop(self):
        contract = flat(read(self.D / 'resources/contract.md'))
        self.has('start nothing new', contract, 'contract.md')
        self.has('never relaunch', contract, 'contract.md')

    def test_price_table(self):
        calibration = read(self.D / 'resources/host-cost-calibration.md')
        self.has('## Price per tier', calibration, 'calibration')
        self.has('| 2.00 | 10.00 | 0.10 |', calibration, 'calibration')
        self.has('| 4.00 | 20.00 | 0.20 |', calibration, 'calibration')
        self.has('2026-11-03', calibration, 'calibration')

    def test_lane_worker_role(self):
        self.has('| Lane worker in manager-worker execution',
                 read(self.D / 'resources/host-cost-calibration.md'), 'calibration')

    def test_fallbacks(self):
        self.has('no manager-worker offer', flat(read(self.D / 'SKILL.md')), 'SKILL.md')


class PlanningHandoff(PhraseCase):
    P = WF / 'skills/planning'

    def test_task_template(self):
        contract = read(self.P / 'resources/contract.md')
        self.has('Lane: L1', contract, 'contract.md')
        self.has('Executor: worker (Standard/`medium`) | worker (Fast/`low`) | parent', contract, 'contract.md')
        self.has('| Task | Status | Readiness | Lane | Executor | Depends on | Files |', contract, 'contract.md')
        self.has('complete code or is one mechanical file', flat(contract), 'contract.md')

    def test_reply_recommends_a_method(self):
        for rel in ('SKILL.md', 'GUIDE.md'):
            text = read(self.P / rel)
            self.has('Execution: <manager-worker | inline> recommended', text, rel)
            self.has('Keep a method the user already chose', flat(text), rel)

    def test_worked_example(self):
        example = read(self.P / 'resources/worked-example.md')
        self.has('Executor: worker', example, 'worked-example.md')
        self.has('Execution: inline recommended', example, 'worked-example.md')


class ExecutorChoice(PhraseCase):
    E = WF / 'skills/plan-execution'

    def test_offer_conditions(self):
        for rel in ('SKILL.md', 'GUIDE.md'):
            text = flat(read(self.E / rel))
            self.has('**Choose the executor, then execute one task at a time.**', text, rel)
            for phrase in ('the host can set a model per agent', 'the session runs a stronger tier',
                           'the remaining worker tasks are large', 'unless the user asks for workers',
                           'make the offer in [executor](resources/executor.md)'):
                self.has(phrase, text, rel)
            self.has('Keep a method the user already chose', text, rel)
            self.has('only question before the first task', text, rel)
            self.lacks('Starting subagents for tasks', text, rel)

    def test_manager_worker_branch(self):
        text = with_executor('SKILL.md')
        self.has("rerun the task's check yourself", text, 'SKILL.md')
        self.has('Workers do not commit', text, 'SKILL.md')
        self.has('five at most', text, 'SKILL.md')
        self.has('a new session resumes at step 2', text, 'SKILL.md')

    def test_old_plan_without_executor_lines(self):
        self.has('written without `Executor` lines', with_executor('SKILL.md'), 'SKILL.md')

    def test_records(self):
        self.has('Executor and branch: <inline', read(self.E / 'SKILL.md'), 'SKILL.md')
        contract = flat(read(self.E / 'resources/contract.md'))
        self.has('- Executor:', contract, 'contract.md')
        self.has('- Built by:', contract, 'contract.md')


class CoordinatorAndGuard(PhraseCase):
    def test_coordinator(self):
        bounded = flat(read(WF / 'SKILL.md').split('## Bounded execution')[1].split('\n## ')[0])
        self.has('manager-worker execution pays', bounded, 'Bounded execution')
        self.has('up to 5 for a run the user approves', bounded, 'Bounded execution')

    def test_guard_10(self):
        guards = flat(read(WF / 'references/anti-loop.md'))
        self.has('manager-worker execution of READY plan tasks', guards, 'anti-loop.md')
        self.has('up to five when the user approves that number for the run', guards, 'anti-loop.md')
        self.has('no nested spawning', guards, 'anti-loop.md')

    def test_references(self):
        for rel, phrase in (('capability-coexistence.md', 'up to five when the user approves'),
                            ('capability-registry.md', 'up to 5 with approval'),
                            ('invocation-adapter.md', 'up to five for a run the user approves')):
            self.has(phrase, flat(read(WF / 'references' / rel)), rel)


class TrialResult(PhraseCase):
    """The 2026-11-29 trial: five short tasks cost 37% more as manager-worker, at equal quality."""

    def test_offer_needs_large_tasks(self):
        for rel in ('SKILL.md', 'GUIDE.md'):
            text = with_executor(rel)
            self.has('the remaining worker tasks are large', text, rel)
            self.has('whenever the user asks for it', text, rel)
            self.has('a session that authorized only commits still gets it', text, rel)
            self.has('Only commits are authorized', text, rel)
            self.lacks('at least two READY worker tasks', text, rel)

    def test_planning_recommends_by_size(self):
        for rel in ('SKILL.md', 'GUIDE.md'):
            text = flat(read(WF / 'skills/planning' / rel))
            self.has('manager-worker when the worker tasks are large', text, rel)
            self.lacks('two or more READY worker tasks', text, rel)

    def test_measured_runs_recorded(self):
        calibration = flat(read(WF / 'skills/delegation/resources/host-cost-calibration.md'))
        self.has('Measured manager-worker runs (Claude Code 2.1.331, 2026-11-29', calibration, 'calibration')
        self.has('$1.86-1.99', calibration, 'calibration')
        self.lacks('Measured manager-worker runs: none yet', calibration, 'calibration')
        for rel in ('SKILL.md', 'GUIDE.md'):
            self.has('37% more', flat(read(WF / 'skills/delegation' / rel)), rel)


class OneWorkerAtATime(PhraseCase):
    """PR 62 review R1: the owner chose one building worker at a time in plan-execution."""
    E = WF / 'skills/plan-execution'

    def test_plan_execution_runs_one_worker_at_a_time(self):
        for rel in ('SKILL.md', 'GUIDE.md'):
            text = with_executor(rel)
            self.has('One worker builds at a time', text, rel)
            self.lacks('the most running at once', text, rel)

    def test_only_the_parent_writes_the_plan(self):
        for rel in ('SKILL.md', 'GUIDE.md'):
            text = with_executor(rel)
            self.has('Only you write the plan', text, rel)
            self.has('a worker carries 3.2-3.5', text, rel)
            self.lacks('a worker carries 3.1-3.5', text, rel)

    def test_delegation_lanes_take_turns_in_plan_execution(self):
        for rel in ('SKILL.md', 'GUIDE.md', 'resources/frontier-and-dag-protocols.md'):
            self.has('one worker builds at a time', flat(read(WF / 'skills/delegation' / rel)), rel)

    def test_planning_reply_names_no_concurrency(self):
        for rel in ('SKILL.md', 'GUIDE.md', 'resources/worked-example.md'):
            self.lacks('at once:', flat(read(WF / 'skills/planning' / rel)), rel)


class ReviewWording(PhraseCase):
    """PR 62 review suggestions S1, S2, S4 and S5."""
    E = WF / 'skills/plan-execution'

    def test_manager_worker_commits_only_when_authorized(self):
        for rel in ('SKILL.md', 'GUIDE.md'):
            text = with_executor(rel)
            self.has('commit it when commits are authorized', text, rel)
            self.lacks('already recorded and committed', text, rel)
        contract = flat(read(WF / 'skills/delegation/resources/contract.md'))
        self.has('committed when commits are authorized', contract, 'contract.md')
        self.lacks('recorded in the plan and committed', contract, 'contract.md')

    def test_planning_recommendation_is_not_a_choice(self):
        for rel in ('SKILL.md', 'GUIDE.md'):
            text = with_executor(rel)
            self.has('a planning recommendation is not a choice', text, rel)
            self.lacks("the plan's hand-off already chose", text, rel)

    def test_executor_offer_is_a_stop(self):
        for rel in ('SKILL.md', 'GUIDE.md'):
            text = flat(read(self.E / rel))
            stops = text.split('**Stop only for these four.**')[1].split('**Review the whole change')[0]
            where = f'step 4 of {rel}'
            self.has('start subagents', stops, where)
            self.has('The executor offer in step 3 is this stop', stops, where)
            self.has('a run with no one to answer it works inline', stops, where)

    def test_review_is_not_independent_of_the_plan(self):
        for rel in ('SKILL.md', 'GUIDE.md'):
            text = flat(read(self.E / rel))
            review = text.split('**Review the whole change against the spec.**')[1].split('**Deliver and report.**')[0]
            self.has('independent of the author, not of the plan', review, f'step 5 of {rel}')
            output = text.split('## Output')[1].split('## Verification')[0]
            self.has('self-review after manager-worker (independent of the author, not of the plan)',
                     output, f'Output of {rel}')


class GuideMirrorsSkill(unittest.TestCase):
    """PR 62 review S6: a rule changed in only one of the two files is caught."""

    def test_guide_equals_skill_body(self):
        for member in ('delegation', 'plan-execution', 'planning'):
            folder = WF / 'skills' / member
            with self.subTest(member=member):
                self.assertEqual(body(read(folder / 'SKILL.md')), body(read(folder / 'GUIDE.md')).lstrip('\n'),
                                 f'{member}: the GUIDE.md body must equal the SKILL.md body')


if __name__ == '__main__':
    unittest.main()
