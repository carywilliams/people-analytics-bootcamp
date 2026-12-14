"""Synthetic HR data for Fernwood Health, a fictional digital health company.

Everything here is generated. No real employer, employee or candidate data.
The same seed always produces the same data, so lessons and tests can rely on
exact numbers.

The simulation runs month by month from 2023-01-01 to the as-of date and
produces the kinds of extracts a people analytics team works with:

    workers            one row per person (current view)
    job_history        effective-dated job rows from the HR system (HRIS)
    compensation       effective-dated base salary rows
    pay_ranges         salary ranges by year, job family group, level and geo zone
    performance        annual ratings, before and after calibration
    requisitions       open roles from the recruiting system (ATS)
    applications       candidates and how far they got
    survey_responses   anonymous engagement survey answers (two waves)
    survey_population  how many people were invited, by department
    headcount_plan     Finance's 2026 plan by department and month

Planted patterns (the lessons ask you to find them; don't read this list first
if you want the analysis to feel real): higher churn in frontline support and
sales, an early-tenure spike, pay below range midpoint driving exits, three
managers with unusually high attrition, a mid-2025 restructuring, lenient
raters fixed by calibration, an unexplained pay gap for women in Engineering,
referral hires staying longer, and engagement that dips where attrition rises.
"""
from __future__ import annotations

import math
import random
from dataclasses import dataclass, field
from datetime import date, timedelta

SEED = 2026
START = date(2023, 1, 1)
AS_OF = date(2026, 11, 30)
COMPANY = "Fernwood Health"
EMAIL_DOMAIN = "fernwood.example"
LOADED_COST_FACTOR = 1.28  # salary x this = fully loaded cost (benefits + employer taxes); an assumption

# department: (business unit, job family, family group, start size, voluntary-churn multiplier, yearly growth)
DEPARTMENTS = {
    "Editorial":           ("Fernwood Media", "Editorial", "Business", 120, 0.9, 0.02),
    "Ad Sales":            ("Fernwood Media", "Sales", "Business", 140, 1.4, 0.03),
    "Marketing":           ("Fernwood Media", "Marketing", "Business", 90, 1.0, 0.02),
    "Media Product":       ("Fernwood Media", "Product", "Tech", 45, 0.8, 0.03),
    "Clinical Operations": ("Fernwood Care", "Clinical", "Ops", 160, 1.1, 0.05),
    "Patient Support":     ("Fernwood Care", "Customer Support", "Ops", 240, 1.8, 0.05),
    "Pharmacy Operations": ("Fernwood Care", "Pharmacy", "Ops", 110, 1.2, 0.04),
    "Care Product":        ("Fernwood Care", "Product", "Tech", 40, 0.8, 0.04),
    "Provider Success":    ("Fernwood Connect", "Customer Success", "Business", 130, 1.3, 0.02),
    "Connect Sales":       ("Fernwood Connect", "Sales", "Business", 100, 1.5, 0.02),
    "Connect Product":     ("Fernwood Connect", "Product", "Tech", 35, 0.8, 0.02),
    "Engineering":         ("Technology", "Engineering", "Tech", 230, 0.9, 0.05),
    "Data & Analytics":    ("Technology", "Data", "Tech", 60, 0.9, 0.05),
    "IT":                  ("Technology", "IT", "Tech", 40, 0.8, 0.02),
    "Finance":             ("Corporate", "Finance", "Business", 45, 0.7, 0.02),
    "People":              ("Corporate", "People", "Business", 40, 0.8, 0.02),
    "Legal":               ("Corporate", "Legal", "Business", 20, 0.6, 0.01),
}
EXEC_DEPT = "Executive Office"
BUSINESS_UNITS = ["Fernwood Media", "Fernwood Care", "Fernwood Connect", "Technology", "Corporate"]
LEGACY_DEPT_NAMES = {"Patient Support": "Pt Support", "Data & Analytics": "Data and Analytics", "Ad Sales": "Ad sales"}

ROLE = {"Editorial": "Editor", "Sales": "Account Executive", "Marketing": "Marketing Specialist",
        "Product": "Product Manager", "Clinical": "Care Coordinator", "Customer Support": "Patient Support Specialist",
        "Pharmacy": "Pharmacy Technician", "Customer Success": "Customer Success Manager",
        "Engineering": "Software Engineer", "Data": "Data Analyst", "IT": "IT Specialist",
        "Finance": "Financial Analyst", "People": "People Partner", "Legal": "Counsel", "Executive": "Executive"}
LEVELS = ["P1", "P2", "P3", "P4", "P5", "M1", "M2", "M3", "E1"]
IC_LEVELS = ["P1", "P2", "P3", "P4", "P5"]
IC_LEVEL_WEIGHTS = [30, 32, 24, 11, 3]

# 2026 range midpoints, zone B, by family group
MIDPOINT_2026 = {
    "Tech":     {"P1": 85000, "P2": 110000, "P3": 140000, "P4": 170000, "P5": 205000,
                 "M1": 165000, "M2": 200000, "M3": 240000, "E1": 300000},
    "Business": {"P1": 62000, "P2": 78000, "P3": 98000, "P4": 120000, "P5": 145000,
                 "M1": 125000, "M2": 155000, "M3": 190000, "E1": 280000},
    "Ops":      {"P1": 44000, "P2": 52000, "P3": 62000, "P4": 76000, "P5": 92000,
                 "M1": 85000, "M2": 110000, "M3": 150000, "E1": 260000},
}
ZONE_FACTOR = {"A": 1.15, "B": 1.00, "C": 0.95}
RANGE_YEARS = [2023, 2024, 2025, 2026]
LOCATIONS = {"New York, NY": "A", "San Francisco, CA": "A", "Charlotte, NC": "B", "Austin, TX": "B",
             "Denver, CO": "B", "Remote - US": "C"}
LOCATION_WEIGHTS = {
    "Tech":     [("San Francisco, CA", 20), ("New York, NY", 15), ("Charlotte, NC", 25), ("Austin, TX", 10), ("Remote - US", 30)],
    "Business": [("New York, NY", 30), ("Charlotte, NC", 35), ("Denver, CO", 10), ("Remote - US", 25)],
    "Ops":      [("Charlotte, NC", 50), ("Austin, TX", 20), ("Remote - US", 30)],
}
MERIT_BY_RATING = {1: 0.0, 2: 0.01, 3: 0.03, 4: 0.045, 5: 0.06}
SOURCES = [("LinkedIn", 35), ("Careers site", 25), ("Indeed", 15), ("Referral", 12), ("Agency", 8), ("University", 5)]
SOURCE_HIRE_BOOST = {"Referral": 2.4, "Agency": 1.6, "LinkedIn": 1.0, "Careers site": 0.9, "Indeed": 0.7, "University": 0.8}
SOURCE_RETENTION = {"Referral": 0.7, "Agency": 1.2, "Indeed": 1.15, "LinkedIn": 1.0, "Careers site": 1.0, "University": 1.05}
OFFER_ACCEPT = {"Referral": 0.9, "Agency": 0.85, "LinkedIn": 0.78, "Careers site": 0.8, "Indeed": 0.72, "University": 0.82}
RECRUITERS = ["R01", "R02", "R03", "R04", "R05", "R06"]
VOL_REASONS = [("Better opportunity", 35), ("Compensation", 20), ("Personal", 13), ("Career change", 12),
               ("Relocation", 10), ("Manager or team", 5), ("Return to school", 5)]
INVOL_REASONS = [("Performance", 55), ("Attendance", 20), ("Position eliminated", 15), ("Policy violation", 10)]

FIRST_W = ["Maya", "Aisha", "Sofia", "Grace", "Priya", "Elena", "Hannah", "Chloe", "Nora", "Imani", "Lucia", "Zoe",
           "Amara", "Leah", "Rosa", "Mei", "Fatima", "Claire", "Naomi", "Jade", "Ana", "Keisha", "Lena", "Tara"]
FIRST_M = ["James", "Marcus", "Diego", "Ethan", "Omar", "Noah", "Caleb", "Andre", "Ravi", "Liam", "Mateo", "Isaac",
           "Darnell", "Kenji", "Samuel", "Victor", "Jamal", "Lucas", "Tyler", "Hassan", "Owen", "Felix", "Kofi", "Ryan"]
FIRST_N = ["Alex", "Jordan", "Taylor", "Morgan", "Riley", "Casey", "Avery", "Quinn", "Rowan", "Sage", "Jamie", "Emerson"]
LAST = ["Garcia", "Nguyen", "Patel", "Johnson", "Okafor", "Kim", "Martinez", "Brooks", "Chen", "Williams", "Reyes",
        "Haddad", "Novak", "Silva", "Thompson", "Ibrahim", "Kowalski", "Bennett", "Morales", "Clarke", "Osei", "Tanaka",
        "Foster", "Ramirez", "Sullivan", "Petrov", "Diaz", "Coleman", "Ahmed", "Fischer", "Lopez", "Grant", "Moreau",
        "Adeyemi", "Walsh", "Ortiz", "Hughes", "Yamamoto", "Price", "Delgado"]

SURVEY_WAVES = [("2026-04", date(2026, 4, 15)), ("2026-10", date(2026, 10, 15))]
SURVEY_ITEMS = {
    "q1": ("Engagement", "I am proud to work for Fernwood."),
    "q2": ("Engagement", "I would recommend Fernwood as a great place to work."),
    "q3": ("Engagement", "I rarely think about looking for a job at another company."),
    "q4": ("Manager", "My manager gives me useful feedback."),
    "q5": ("Manager", "My manager cares about my wellbeing."),
    "q6": ("Growth", "I see a path to grow my career here."),
    "q7": ("Growth", "I have access to the learning I need."),
    "q8": ("Workload", "My workload is manageable."),
    "q9": ("Pay and recognition", "I am paid fairly for the work I do."),
    "q10": ("Pay and recognition", "I am recognized when I do good work."),
}
COMMENTS = {
    ("Workload", -1): ["Workload has been heavy since the team shrank.", "We are short-staffed on most shifts.",
                       "Too many priorities at once and not enough people.", "Queue volume keeps going up and staffing doesn't."],
    ("Workload", 1): ["Workload is reasonable and my manager protects our time."],
    ("Pay and recognition", -1): ["Pay hasn't kept up with the market.", "I found out new hires make more than I do.",
                                   "Raises this year didn't cover cost of living."],
    ("Pay and recognition", 1): ["I feel fairly paid and my work gets noticed."],
    ("Manager", -1): ["My manager is hard to reach and rarely gives feedback.", "Too much turnover in leadership on my team."],
    ("Manager", 1): ["My manager is supportive and gives clear feedback.", "Great team lead, I feel heard."],
    ("Growth", -1): ["Not clear how to get promoted here.", "Few chances to learn new skills in my role."],
    ("Growth", 1): ["Lots of room to grow and try new things."],
}
IDENTIFYING_COMMENTS = ["As the only pharmacist on the Austin night shift, I cover everything alone.",
                        "I'm the one person on the Denver team who handles payroll questions and it's too much.",
                        "Being the newest manager in Legal, I get no onboarding."]



class StableRandom(random.Random):
    """random.Random, but every method is built only on random().

    Python guarantees random() gives the same sequence for the same seed on every
    version; the other methods are allowed to change. Building everything on
    random() keeps this dataset identical on any Python 3.10+.
    """

    def randint(self, a: int, b: int) -> int:
        return a + int(self.random() * (b - a + 1))

    def randrange(self, start: int, stop: int | None = None) -> int:  # type: ignore[override]
        if stop is None:
            start, stop = 0, start
        return start + int(self.random() * (stop - start))

    def choice(self, seq):
        return seq[int(self.random() * len(seq))]

    def choices(self, population, weights=None, k=1):  # type: ignore[override]
        if weights is None:
            return [self.choice(population) for _ in range(k)]
        total = float(sum(weights))
        out = []
        for _ in range(k):
            x, acc = self.random() * total, 0.0
            for item, w in zip(population, weights):
                acc += w
                if x < acc:
                    out.append(item)
                    break
            else:
                out.append(population[-1])
        return out

    def sample(self, population, k):  # type: ignore[override]
        pool = list(population)
        for i in range(k):
            j = i + int(self.random() * (len(pool) - i))
            pool[i], pool[j] = pool[j], pool[i]
        return pool[:k]

    def gauss(self, mu: float = 0.0, sigma: float = 1.0) -> float:
        u1 = 1.0 - self.random()
        u2 = self.random()
        return mu + sigma * math.sqrt(-2.0 * math.log(u1)) * math.cos(2.0 * math.pi * u2)

    def lognormvariate(self, mu: float, sigma: float) -> float:
        return math.exp(self.gauss(mu, sigma))

    def expovariate(self, lambd: float = 1.0) -> float:
        return -math.log(1.0 - self.random()) / lambd


def iso(d: date | None) -> str:
    return d.isoformat() if d else ""


def month_start(d: date) -> date:
    return d.replace(day=1)


def next_month(d: date) -> date:
    return (d.replace(day=28) + timedelta(days=4)).replace(day=1)


def month_end(d: date) -> date:
    return next_month(d) - timedelta(days=1)


def pay_mid(year: int, group: str, level: str, zone: str) -> float:
    return MIDPOINT_2026[group][level] / (1.03 ** (2026 - min(year, 2026))) * ZONE_FACTOR[zone]


def build_pay_ranges() -> list[dict]:
    rows = []
    for year in RANGE_YEARS:
        for group, levels in MIDPOINT_2026.items():
            for level in levels:
                for zone in ZONE_FACTOR:
                    mid = round(pay_mid(year, group, level, zone), -2)
                    rows.append({"range_year": year, "family_group": group, "job_level": level, "geo_zone": zone,
                                 "range_min": round(mid * 0.82, -2), "range_mid": mid, "range_max": round(mid * 1.18, -2)})
    return rows


@dataclass
class Person:
    id: str
    first: str
    last: str
    gender: str
    etype: str            # Regular, Intern, Contractor
    fte: float
    dept: str
    level: str
    location: str
    manager: str | None
    hire: date            # most recent hire
    orig_hire: date
    latent: float         # true performance, roughly N(0, 1)
    salary: float
    source: str | None = None
    active: bool = True
    term: date | None = None
    ends: date | None = None          # planned end for interns and contractors
    rating: int | None = None
    level_since: date | None = None
    rehired: bool = False
    churn_mult: float = 1.0
    reports: list = field(default_factory=list)

    @property
    def bu(self) -> str:
        return "Corporate" if self.dept == EXEC_DEPT else DEPARTMENTS[self.dept][0]

    @property
    def family(self) -> str:
        return "Executive" if self.dept == EXEC_DEPT else DEPARTMENTS[self.dept][1]

    @property
    def group(self) -> str:
        return "Business" if self.dept == EXEC_DEPT else DEPARTMENTS[self.dept][2]

    @property
    def zone(self) -> str:
        return LOCATIONS[self.location]


def title_for(p: Person) -> str:
    if p.etype == "Intern":
        return f"{ROLE[p.family]} Intern"
    if p.etype == "Contractor":
        return f"Contract {ROLE[p.family]}"
    base = ROLE[p.family]
    return {"P1": f"Associate {base}", "P2": base, "P3": f"Senior {base}", "P4": f"Lead {base}",
            "P5": f"Principal {base}", "M1": f"Manager, {p.family}", "M2": f"Senior Manager, {p.family}",
            "M3": f"Director, {p.family}", "E1": "Vice President" if p.family != "Executive" else "Executive"}[p.level]


class Sim:
    def __init__(self, seed: int):
        self.r = StableRandom(seed)
        self.people: dict[str, Person] = {}
        self.job_rows: list[dict] = []
        self.comp_rows: list[dict] = []
        self.perf_rows: list[dict] = []
        self.reqs: list[dict] = []
        self.apps: list[dict] = []
        self.next_emp = 10001
        self.next_req = 1
        self.next_cand = 1
        self.next_app = 1
        self.open_reqs: list[dict] = []
        self.ratings: dict[tuple[str, int], int] = {}
        self.lenient: set[str] = set()
        self.bu_leader: dict[str, str] = {}
        self.dept_head: dict[str, str] = {}
        self.m1: dict[str, list[str]] = {}
        self.ceo = ""

    # ---------- helpers ----------
    def pick(self, pairs):
        return self.r.choices([p for p, _ in pairs], weights=[w for _, w in pairs])[0]

    def new_id(self) -> str:
        eid = f"E{self.next_emp}"
        self.next_emp += 1
        return eid

    def name(self, gender: str) -> tuple[str, str]:
        pool = FIRST_W if gender == "Woman" else FIRST_M if gender == "Man" else FIRST_N
        return self.r.choice(pool), self.r.choice(LAST)

    def gender_for(self, dept: str) -> str:
        w = {"Engineering": 0.3, "Data & Analytics": 0.38, "IT": 0.3, "Patient Support": 0.7,
             "Clinical Operations": 0.72, "People": 0.75}.get(dept, 0.5)
        x = self.r.random()
        if x < 0.02:
            return "Non-binary"
        if x < 0.05:
            return "Undisclosed"
        return "Woman" if self.r.random() < w else "Man"

    def hire_salary(self, p: Person, when: date) -> float:
        cr = min(1.12, max(0.82, self.r.gauss(0.95, 0.06)))
        if p.gender == "Woman" and p.dept in ("Engineering", "Data & Analytics"):
            cr -= 0.035  # planted: unexplained gap
        return round(pay_mid(when.year, p.group, p.level, p.zone) * cr / 500) * 500

    def compa(self, p: Person, when: date) -> float:
        return p.salary / pay_mid(when.year, p.group, p.level, p.zone)

    def row(self, p: Person, when: date, action: str, reason: str = "", status: str = "Active",
            term_type: str = "", term_reason: str = "", regretted: str = "") -> None:
        dept = p.dept
        if when < date(2024, 1, 1) and dept in LEGACY_DEPT_NAMES and self.r.random() < 0.06:
            dept = LEGACY_DEPT_NAMES[dept]
        if dept == "Engineering" and when < date(2024, 1, 1) and self.r.random() < 0.02:
            dept = "Engineering "
        self.job_rows.append({
            "row_id": len(self.job_rows) + 1, "employee_id": p.id, "effective_date": iso(when),
            "action": action, "action_reason": reason, "employee_type": p.etype, "status": status,
            "business_unit": p.bu, "department": dept, "job_family": p.family, "job_level": p.level,
            "job_title": title_for(p), "manager_id": p.manager or "", "location": p.location,
            "geo_zone": p.zone, "fte": p.fte, "termination_type": term_type,
            "termination_reason": term_reason, "regretted": regretted,
        })

    def comp(self, p: Person, when: date, reason: str) -> None:
        if p.etype == "Regular" or reason in ("Hire", "Rehire"):
            self.comp_rows.append({"row_id": len(self.comp_rows) + 1, "employee_id": p.id, "effective_date": iso(when),
                                   "base_salary": int(p.salary), "currency": "USD", "reason": reason})

    def managers_in(self, dept: str) -> list[Person]:
        return [self.people[m] for m in self.m1.get(dept, []) if self.people[m].active and self.people[m].level == "M1"]

    def head_or_leader(self, dept: str) -> str:
        head = self.dept_head.get(dept)
        if head and self.people[head].active:
            return head
        return self.bu_leader[DEPARTMENTS[dept][0]]

    def best_manager(self, dept: str, exclude: str | None = None) -> str:
        cands = [m for m in self.managers_in(dept) if m.id != exclude]
        if not cands:
            head = self.dept_head.get(dept)
            if head and head != exclude and self.people[head].active:
                return head
            return self.bu_leader[DEPARTMENTS[dept][0]] if dept in DEPARTMENTS else self.ceo
        low = min(len(m.reports) for m in cands)
        return self.r.choice([m for m in cands if len(m.reports) == low]).id

    def set_manager(self, p: Person, mgr_id: str | None) -> None:
        if p.manager and p.manager in self.people and p.id in self.people[p.manager].reports:
            self.people[p.manager].reports.remove(p.id)
        p.manager = mgr_id
        if mgr_id:
            self.people[mgr_id].reports.append(p.id)

    # ---------- people ----------
    def add(self, dept: str, level: str, when: date, etype: str = "Regular", manager: str | None = None,
            orig: date | None = None, source: str | None = None, location: str | None = None) -> Person:
        gender = self.gender_for(dept if dept != EXEC_DEPT else "Finance")
        first, last = self.name(gender)
        group = "Business" if dept == EXEC_DEPT else DEPARTMENTS[dept][2]
        hired = orig or when
        p = Person(id=self.new_id(), first=first, last=last, gender=gender, etype=etype,
                   fte=0.5 if (etype == "Regular" and level in ("P1", "P2") and self.r.random() < 0.04) else 1.0,
                   dept=dept, level=level, location=location or self.pick(LOCATION_WEIGHTS[group]),
                   manager=None, hire=hired, orig_hire=hired, latent=self.r.gauss(0, 1), salary=0,
                   source=source, level_since=hired)
        self.people[p.id] = p
        p.salary = self.hire_salary(p, when) if etype == "Regular" else round(
            pay_mid(when.year, p.group, "P1", p.zone) * (0.45 if etype == "Intern" else 1.1) / 500) * 500
        if manager is None and dept != EXEC_DEPT:
            manager = self.best_manager(dept) if level in IC_LEVELS else None
        if level == "M1" and etype == "Regular":
            self.m1.setdefault(dept, []).append(p.id)
        if manager:
            self.set_manager(p, manager)
        self.row(p, hired, "Hire", "New hire" if etype == "Regular" else etype)
        self.comp(p, hired, "Hire")
        return p

    def seed_company(self) -> None:
        r = self.r
        ceo = self.add(EXEC_DEPT, "E1", START, orig=date(2016, 3, 1))
        self.ceo = ceo.id
        for bu in BUSINESS_UNITS:
            leader = self.add(EXEC_DEPT, "E1", START, manager=ceo.id,
                              orig=date(2016 + r.randrange(0, 5), r.randrange(1, 13), 1))
            self.bu_leader[bu] = leader.id
        for dept, (bu, fam, group, size, mult, growth) in DEPARTMENTS.items():
            def tenure_start() -> date:
                years = min(8.5, r.expovariate(1 / 2.6))
                return START - timedelta(days=int(years * 365) + 1)
            head = self.add(dept, "M3" if size >= 150 else "M2", START, manager=self.bu_leader[bu], orig=tenure_start())
            self.dept_head[dept] = head.id
            for _ in range(max(1, round(size / 9))):
                self.add(dept, "M1", START, manager=head.id, orig=tenure_start())
            for _ in range(size - 1 - max(1, round(size / 9))):
                self.add(dept, self.pick(list(zip(IC_LEVELS, IC_LEVEL_WEIGHTS))), START, orig=tenure_start())
        m1s = [p for p in self.people.values() if p.level == "M1"]
        for dept in ("Patient Support", "Ad Sales", "Engineering"):
            choice = r.choice([m for m in m1s if m.dept == dept])
            choice.churn_mult = 1.9
        for m in r.sample(m1s, 8):
            self.lenient.add(m.id)
        for p in self.people.values():  # one rating from the 2022 cycle so 2023 merit has an input
            self.ratings[(p.id, 2022)] = self.rating_from(p.latent + r.gauss(0, 0.5))

    @staticmethod
    def rating_from(score: float) -> int:
        return 1 if score < -1.75 else 2 if score < -1.0 else 3 if score < 0.75 else 4 if score < 1.65 else 5

    # ---------- events ----------
    def terminate(self, p: Person, last_day: date, term_type: str, reason: str) -> None:
        eff = last_day + timedelta(days=1)
        regretted = ""
        if term_type == "Voluntary":
            good = (p.rating or 3) >= 4 or ((p.rating or 3) == 3 and p.level in ("P3", "P4", "P5", "M1", "M2", "M3")
                                            and self.r.random() < 0.4)
            regretted = "Y" if good else "N"
        p.active, p.term = False, last_day
        self.row(p, eff, "Termination", reason, status="Terminated", term_type=term_type,
                 term_reason=reason, regretted=regretted)
        mgr_id = p.manager
        if p.manager:
            self.set_manager(p, None)
            p.manager = mgr_id  # keep for history
        for rid in list(p.reports):
            rep = self.people[rid]
            if not rep.active:
                continue
            new = self.best_manager(rep.dept, exclude=p.id) if rep.level in IC_LEVELS else (
                self.bu_leader.get(DEPARTMENTS.get(rep.dept, ("Corporate",))[0], self.ceo))
            self.set_manager(rep, new)
            self.row(rep, eff, "Manager Change", "Manager left")
        p.reports.clear()
        if p.etype == "Regular" and p.dept != EXEC_DEPT and (term_type != "Involuntary" or reason != "Restructuring"):
            if self.r.random() < 0.88:
                self.open_req(p.dept, p.level, last_day - timedelta(days=self.r.randint(7, 21)), "Backfill", p.id)

    def open_req(self, dept: str, level: str, opened: date, kind: str, replaces: str | None = None) -> None:
        group = DEPARTMENTS[dept][2]
        median = {"Tech": 52, "Business": 40, "Ops": 28}[group] * (1.25 if level in ("P4", "P5", "M2", "M3") else 1.0)
        ttf = max(8, int(self.r.lognormvariate(math.log(median), 0.45)))
        req = {"req_id": f"REQ-{self.next_req:05d}", "req_type": kind, "business_unit": DEPARTMENTS[dept][0],
               "department": dept, "job_family": DEPARTMENTS[dept][1], "job_level": level,
               "location": self.pick(LOCATION_WEIGHTS[group]),
               "hiring_manager_id": self.dept_head.get(dept, "") if level in ("M1", "M2", "M3") else self.best_manager(dept),
               "recruiter_id": self.r.choice(RECRUITERS), "opened_date": opened, "status": "Open",
               "closed_date": None, "hired_employee_id": "", "start_date": None, "replaces_employee_id": replaces or "",
               "_fill": opened + timedelta(days=ttf), "_cancel": self.r.random() < 0.07}
        self.next_req += 1
        self.reqs.append(req)
        self.open_reqs.append(req)

    def fill_reqs(self, upto: date) -> None:
        still = []
        for req in self.open_reqs:
            if req["_fill"] > upto:
                still.append(req)
                continue
            if req["_cancel"]:
                req["status"], req["closed_date"] = "Cancelled", req["_fill"]
                self.make_applicants(req, hired_source=None)
                continue
            source = self.pick([(s, w * SOURCE_HIRE_BOOST[s]) for s, w in SOURCES])
            start = req["_fill"] + timedelta(days=self.r.randint(10, 24))
            req["status"], req["closed_date"], req["start_date"] = "Filled", req["_fill"], start
            rehire = self.maybe_rehire(req, start)
            if rehire:
                req["hired_employee_id"] = rehire.id
                self.make_applicants(req, hired_source="Former employee", employee_id=rehire.id)
                continue
            level = req["job_level"]
            mgr = (self.head_or_leader(req["department"]) if level == "M1" else
                   self.bu_leader[req["business_unit"]] if level in ("M2", "M3") else None)
            p = self.add(req["department"], level, start, source=source, location=req["location"], manager=mgr)
            if level in ("M2", "M3"):
                self.replace_head(p)
            req["hired_employee_id"] = p.id
            self.make_applicants(req, hired_source=source, employee_id=p.id)
        self.open_reqs = still

    def replace_head(self, p: Person) -> None:
        dept = p.dept
        old = self.dept_head.get(dept)
        self.set_manager(p, self.bu_leader[DEPARTMENTS[dept][0]])
        self.dept_head[dept] = p.id
        leader = self.bu_leader[DEPARTMENTS[dept][0]]
        for q in list(self.people.values()):
            if not q.active or q.dept != dept or q.id == p.id:
                continue
            if q.level == "M1" and q.manager != p.id:
                self.set_manager(q, p.id)
                self.row(q, p.hire, "Manager Change", "New department head")
            elif q.level in IC_LEVELS and q.manager == leader:
                self.set_manager(q, self.best_manager(dept))
                self.row(q, p.hire, "Manager Change", "Moved to a team")
        if old and old in self.people:
            self.people[old].reports = [x for x in self.people[old].reports if self.people[x].active]

    def maybe_rehire(self, req: dict, start: date) -> Person | None:
        if self.r.random() > 0.025:
            return None
        pool = [p for p in self.people.values() if not p.active and p.etype == "Regular" and p.dept == req["department"]
                and p.term and 90 <= (start - p.term).days <= 540 and (p.rating or 3) >= 3 and not p.rehired]
        if not pool:
            return None
        p = self.r.choice(pool)
        p.active, p.term, p.hire, p.rehired = True, None, start, True
        p.level, p.level_since = req["job_level"], start
        if p.level == "M1":
            self.m1.setdefault(p.dept, []).append(p.id)
        p.salary = self.hire_salary(p, start)
        self.set_manager(p, self.best_manager(p.dept) if p.level in IC_LEVELS else self.head_or_leader(p.dept))
        self.row(p, start, "Rehire", "Rehire")
        self.comp(p, start, "Rehire")
        return p

    def make_applicants(self, req: dict, hired_source: str | None, employee_id: str | None = None) -> None:
        r = self.r
        group = DEPARTMENTS[req["department"]][2]
        n = r.randint(*{"Tech": (22, 40), "Business": (16, 30), "Ops": (10, 22)}[group])
        opened = req["opened_date"]
        closed = req["closed_date"] or AS_OF
        hired_index = r.randrange(n) if hired_source else -1
        stages = [("screen_date", "Applied"), ("hm_interview_date", "Screen"),
                  ("onsite_date", "Hiring manager"), ("offer_date", "Onsite")]
        odds = [0.25, 0.45, 0.5, 0.35]
        for i in range(n):
            app = {"application_id": f"APP-{self.next_app:06d}", "req_id": req["req_id"],
                   "candidate_id": f"C{self.next_cand:06d}", "source": self.pick(SOURCES),
                   "applied_date": None, "screen_date": None, "hm_interview_date": None, "onsite_date": None,
                   "offer_date": None, "offer_decision": "", "decision_date": None, "rejected_stage": "",
                   "withdrew": "N", "employee_id": ""}
            self.next_app += 1
            self.next_cand += 1
            if i == hired_index:
                app["source"], app["offer_decision"], app["employee_id"] = hired_source, "Accepted", employee_id or ""
                steps = [r.randint(2, 9), r.randint(3, 8), r.randint(4, 10), r.randint(2, 7), r.randint(1, 4)]
                avail = max(1, (closed - opened).days)
                if sum(steps) > avail:
                    steps = [int(x * avail / sum(steps)) for x in steps]
                d = closed - timedelta(days=sum(steps))
                app["applied_date"] = d
                for (key, _), step in zip(stages + [("decision_date", "")], steps):
                    d = d + timedelta(days=step)
                    app[key] = d
                self.apps.append(app)
                continue
            d = opened + timedelta(days=r.randint(0, max(3, (closed - opened).days - 10)))
            app["applied_date"] = min(d, closed)
            reached_offer = True
            for (key, stage_name), p_next in zip(stages, odds):
                if r.random() > p_next:
                    app["rejected_stage"] = stage_name
                    app["withdrew"] = "Y" if r.random() < 0.15 else "N"
                    reached_offer = False
                    break
                nd = d + timedelta(days=r.randint(3, 12))
                if nd > closed:
                    if req["status"] != "Open":
                        app["rejected_stage"] = stage_name  # role closed before they moved on
                    reached_offer = False
                    break
                d = nd
                app[key] = d
            if reached_offer:
                decided = d + timedelta(days=r.randint(1, 5))
                if decided <= closed:
                    app["offer_decision"], app["decision_date"] = "Declined", decided
            self.apps.append(app)

    # ---------- monthly cycle ----------
    def run(self) -> None:
        r = self.r
        self.seed_company()
        m = START
        while m <= AS_OF:
            m_end = min(month_end(m), AS_OF)
            if m.month == 2:
                self.rate_cycle(m.year - 1, date(m.year, 1, 31))
            if m.month == 4:
                self.merit(m)
            if m.month in (4, 10):
                self.promotions(m)
            if m.month == 6:
                self.interns(m)
            if m.month in (1, 4, 7, 10):
                self.contractors(m)
            self.growth_reqs(m)
            if m == date(2025, 6, 1):
                self.restructure(date(2025, 6, 13))
            self.attrition(m, m_end)
            self.transfers(m, m_end)
            self.end_assignments(m, m_end)
            self.fill_reqs(m_end)
            m = next_month(m)
        # offers accepted in November with start dates in December are already future-dated rows
        for req in self.reqs:
            if req["status"] == "Open":
                self.make_applicants(req, hired_source=None)

    def growth_reqs(self, m: date) -> None:
        for dept, (_, _, _, size, _, growth) in DEPARTMENTS.items():
            if m >= date(2025, 4, 1) and m < date(2025, 10, 1) and DEPARTMENTS[dept][0] == "Fernwood Connect":
                continue  # hiring freeze around the restructuring
            expected = size * growth * 1.6 / 12
            n = int(expected) + (1 if self.r.random() < expected - int(expected) else 0)
            for _ in range(n):
                self.open_req(dept, self.pick(list(zip(IC_LEVELS, IC_LEVEL_WEIGHTS))),
                              m + timedelta(days=self.r.randint(0, 27)), "New")

    def hazard(self, p: Person, m: date) -> tuple[float, float]:
        if p.etype != "Regular" or p.dept == EXEC_DEPT:
            return 0.0, 0.0
        if p.level in ("M3", "E1"):
            return 0.002, 0.0005
        tenure_m = (m - p.hire).days / 30.4
        t = 1.6 if tenure_m < 6 else 1.4 if tenure_m < 12 else 1.1 if tenure_m < 24 else 0.9 if tenure_m < 48 else 0.7
        cr = self.compa(p, m)
        c = 1.5 if cr < 0.9 else 0.8 if cr > 1.05 else 1.0
        rating = p.rating or 3
        q = {1: 1.3, 2: 1.3, 3: 1.0, 4: 1.0, 5: 1.25}[rating]
        mgr = self.people.get(p.manager) if p.manager else None
        mm = mgr.churn_mult if mgr else 1.0
        season = {1: 1.2, 4: 1.25, 12: 0.7}.get(m.month, 1.0)
        lvl = 0.8 if p.level.startswith("M") else 1.0
        src = SOURCE_RETENTION.get(p.source or "", 1.0) if tenure_m < 18 else 1.0
        vol = 0.0088 * DEPARTMENTS[p.dept][4] * t * c * q * mm * season * lvl * src
        inv = 0.0029 * {1: 4.0, 2: 2.0}.get(rating, 0.8 if rating >= 4 else 1.0)
        return vol, inv

    def attrition(self, m: date, m_end: date) -> None:
        r = self.r
        for p in list(self.people.values()):
            if not p.active or p.etype != "Regular" or p.hire > m_end:
                continue
            vol, inv = self.hazard(p, m)
            x = r.random()
            if x >= vol + inv:
                continue
            days = (m_end - max(m, p.hire)).days
            if days < 1:
                continue
            last_day = max(m, p.hire) + timedelta(days=r.randint(1, days))
            if x < vol:
                weights = list(VOL_REASONS)
                if self.compa(p, m) < 0.9:
                    weights = [(k, w * (2.5 if k == "Compensation" else 1)) for k, w in weights]
                mgr = self.people.get(p.manager) if p.manager else None
                if mgr and mgr.churn_mult > 1:
                    weights = [(k, w * (5 if k == "Manager or team" else 1)) for k, w in weights]
                self.terminate(p, last_day, "Voluntary", self.pick(weights))
            elif x < vol + inv:
                self.terminate(p, last_day, "Involuntary", self.pick(INVOL_REASONS))
        # resignations already given notice for December (future-dated terminations)
        if m == month_start(AS_OF):
            for p in [q for q in self.people.values() if q.active and q.etype == "Regular" and q.dept != EXEC_DEPT]:
                if r.random() < 0.006:
                    eff = AS_OF + timedelta(days=r.randint(3, 30))
                    self.row(p, eff, "Termination", "Better opportunity", status="Terminated",
                             term_type="Voluntary", term_reason="Better opportunity", regretted="N")

    def restructure(self, last_day: date) -> None:
        pool = [p for p in self.people.values() if p.active and p.etype == "Regular"
                and p.dept in ("Connect Sales", "Provider Success") and p.level in IC_LEVELS]
        for p in self.r.sample(pool, k=round(len(pool) * 0.09)):
            self.terminate(p, last_day, "Involuntary", "Restructuring")

    def transfers(self, m: date, m_end: date) -> None:
        r = self.r
        for p in list(self.people.values()):
            if not p.active or p.etype != "Regular" or p.level not in IC_LEVELS or p.hire > m:
                continue
            x = r.random()
            when = m + timedelta(days=r.randint(0, (m_end - m).days))
            if x < 0.004:
                options = [d for d, v in DEPARTMENTS.items() if v[1] == p.family and d != p.dept]
                if options:
                    p.dept = r.choice(options)
                    self.set_manager(p, self.best_manager(p.dept))
                    self.row(p, when, "Transfer", "Lateral move")
            elif x < 0.007:
                p.location = self.pick(LOCATION_WEIGHTS[p.group])
                self.row(p, when, "Data Change", "Location change")
                if r.random() < 0.25:  # a same-day correction: two rows, same date
                    self.row(p, when, "Data Change", "Correction")

    def promotions(self, m: date) -> None:
        r = self.r
        for p in list(self.people.values()):
            if not p.active or p.etype != "Regular" or p.level not in ("P1", "P2", "P3", "P4"):
                continue
            months = (m - (p.level_since or p.hire)).days / 30.4
            rating = p.rating or 3
            chance = 0.0
            if months >= 12 and rating >= 4:
                chance = 0.28 if rating == 5 else 0.16
            elif months >= 24 and rating == 3:
                chance = 0.06
            if r.random() < chance:
                p.level = IC_LEVELS[IC_LEVELS.index(p.level) + 1]
                p.level_since = m
                floor = pay_mid(m.year, p.group, p.level, p.zone) * 0.84
                p.salary = round(max(p.salary * (1 + r.uniform(0.07, 0.11)), floor) / 500) * 500
                self.row(p, m, "Promotion", "Promotion")
                self.comp(p, m, "Promotion")
        for dept in DEPARTMENTS:  # split overloaded teams
            for mgr in self.managers_in(dept):
                if len(mgr.reports) > 13:
                    pool = [self.people[x] for x in mgr.reports if self.people[x].level in ("P3", "P4")]
                    if not pool:
                        continue
                    new = r.choice(pool)
                    new.level, new.level_since = "M1", m
                    self.m1.setdefault(dept, []).append(new.id)
                    new.salary = round(max(new.salary * 1.08, pay_mid(m.year, new.group, "M1", new.zone) * 0.85) / 500) * 500
                    self.set_manager(new, self.head_or_leader(dept))
                    self.row(new, m, "Promotion", "Promotion to manager")
                    self.comp(new, m, "Promotion")
                    for x in list(mgr.reports)[:6]:
                        if x != new.id:
                            self.set_manager(self.people[x], new.id)
                            self.row(self.people[x], m, "Manager Change", "Team split")

    def merit(self, m: date) -> None:
        for p in self.people.values():
            if not p.active or p.etype != "Regular" or p.hire > date(m.year - 1, 10, 1):
                continue
            rating = self.ratings.get((p.id, m.year - 1)) or p.rating or 3
            pct = MERIT_BY_RATING[rating] + self.r.uniform(-0.004, 0.004)
            if pct <= 0:
                continue
            p.salary = round(p.salary * (1 + pct) / 100) * 100
            self.comp(p, m, "Merit")

    def rate_cycle(self, year: int, completed: date) -> None:
        r = self.r
        for p in self.people.values():
            if not p.active or p.etype != "Regular" or p.hire > date(year, 10, 1) or p.dept == EXEC_DEPT:
                continue
            score = p.latent * 0.8 + r.gauss(0, 0.55)
            final = self.rating_from(score)
            pre = self.rating_from(score + (0.6 if p.manager in self.lenient else 0) + r.gauss(0, 0.15))
            potential = "High" if p.latent + r.gauss(0, 0.6) > 1.0 else "Low" if p.latent + r.gauss(0, 0.6) < -0.9 else "Medium"
            self.ratings[(p.id, year)] = final
            p.rating = final
            self.perf_rows.append({"employee_id": p.id, "cycle_year": year, "manager_id": p.manager or "",
                                   "rating_pre_calibration": pre, "rating_final": final, "potential": potential,
                                   "completed_date": iso(completed)})

    def interns(self, m: date) -> None:
        for _ in range(self.r.randint(30, 40)):
            dept = self.r.choice(["Engineering", "Data & Analytics", "Marketing", "Media Product", "Finance", "Editorial"])
            start = date(m.year, 6, self.r.choice([2, 9]))
            if start > AS_OF:
                continue
            p = self.add(dept, "P1", start, etype="Intern")
            p.ends = date(m.year, 8, self.r.randint(15, 29))

    def contractors(self, m: date) -> None:
        for _ in range(self.r.randint(10, 18)):
            dept = self.r.choice(["Engineering", "Patient Support", "Editorial", "IT", "Clinical Operations", "Marketing"])
            start = m + timedelta(days=self.r.randint(0, 20))
            if start > AS_OF:
                continue
            p = self.add(dept, self.r.choice(["P2", "P3"]), start, etype="Contractor")
            p.ends = start + timedelta(days=self.r.randint(90, 360))

    def end_assignments(self, m: date, m_end: date) -> None:
        for p in self.people.values():
            if p.active and p.etype in ("Intern", "Contractor") and p.ends and m <= p.ends <= m_end:
                kind = "End of internship" if p.etype == "Intern" else "End of contract"
                self.terminate(p, p.ends, kind, kind)


def _survey(sim: Sim) -> tuple[list[dict], list[dict]]:
    r = StableRandom(SEED + 7)
    rows, population = [], []
    rid = 1
    for wave, day in SURVEY_WAVES:
        active = []
        for p in sim.people.values():
            st = _state_on(sim, p.id, day)
            if st and st["status"] == "Active" and st["employee_type"] == "Regular" and (day - p.hire).days >= 30 \
                    and p.dept != EXEC_DEPT:
                active.append((p, st))
        counts: dict[str, int] = {}
        for p, st in active:
            dept = _clean_dept(st["department"])
            counts[dept] = counts.get(dept, 0) + 1
            respond = 0.66 if dept == "Patient Support" else 0.8
            if r.random() > respond:
                continue
            mgr = sim.people.get(st["manager_id"]) if st["manager_id"] else None
            base = 0.25 - 0.35 * (DEPARTMENTS[dept][4] - 1.0) - (0.5 if mgr and mgr.churn_mult > 1 else 0)
            base += 0.25 * (sim.compa(p, day) - 0.95) * 4 + r.gauss(0, 0.6)
            if p.term and p.term <= day + timedelta(days=180):
                base -= 0.6  # people about to leave are less engaged
            if wave == "2026-10" and dept == "Patient Support":
                base -= 0.25
            tenure_y = (day - p.hire).days / 365
            answers = {}
            for q, (driver, _) in SURVEY_ITEMS.items():
                adj = {"Workload": -0.35 if DEPARTMENTS[dept][2] == "Ops" else 0.1,
                       "Pay and recognition": 0.6 * (sim.compa(p, day) - 0.95) * 4 - 0.15,
                       "Manager": -0.6 if mgr and mgr.churn_mult > 1 else 0.15,
                       "Growth": -0.2 if tenure_y > 3 else 0.1, "Engagement": 0.0}[driver]
                v = 3.4 + 0.7 * base + adj + r.gauss(0, 0.7)
                answers[q] = int(min(5, max(1, round(v))))
            enps = int(min(10, max(0, round(7.3 + 1.6 * base + r.gauss(0, 1.6)))))
            comment = ""
            if r.random() < 0.3:
                driver = min(["Workload", "Pay and recognition", "Manager", "Growth"],
                             key=lambda d: sum(answers[q] for q, (dd, _) in SURVEY_ITEMS.items() if dd == d))
                mood = -1 if answers[[q for q, (dd, _) in SURVEY_ITEMS.items() if dd == driver][0]] <= 3 else 1
                comment = r.choice(COMMENTS[(driver, mood)])
                if r.random() < 0.01:
                    comment = r.choice(IDENTIFYING_COMMENTS)
            rows.append({"response_id": f"S{rid:05d}", "wave": wave, "business_unit": DEPARTMENTS[dept][0],
                         "department": dept,
                         "tenure_band": "<1 year" if tenure_y < 1 else "1-2 years" if tenure_y < 2 else
                         "2-5 years" if tenure_y < 5 else "5+ years",
                         "level_group": "People manager" if st["job_level"].startswith("M") else "Individual contributor",
                         **answers, "enps": enps, "comment": comment})
            rid += 1
        for dept, n in counts.items():
            population.append({"wave": wave, "department": dept, "invited": n})
    return rows, population


_STATE_CACHE: dict[int, dict[str, list[dict]]] = {}


def _rows_by_emp(sim: Sim) -> dict[str, list[dict]]:
    key = id(sim)
    if key not in _STATE_CACHE:
        idx: dict[str, list[dict]] = {}
        for row in sim.job_rows:
            idx.setdefault(row["employee_id"], []).append(row)
        _STATE_CACHE[key] = idx
    return _STATE_CACHE[key]


def _state_on(sim: Sim, emp: str, day: date) -> dict | None:
    best = None
    for row in _rows_by_emp(sim).get(emp, []):
        if row["effective_date"] <= iso(day):
            if best is None or (row["effective_date"], row["row_id"]) > (best["effective_date"], best["row_id"]):
                best = row
    return best


def _clean_dept(name: str) -> str:
    name = name.strip()
    reverse = {v: k for k, v in LEGACY_DEPT_NAMES.items()}
    return reverse.get(name, name)


def _plan(sim: Sim) -> list[dict]:
    jan1 = date(2026, 1, 1)
    start_hc: dict[str, int] = {}
    pay: dict[str, list[float]] = {}
    for p in sim.people.values():
        st = _state_on(sim, p.id, jan1)
        if st and st["status"] == "Active" and st["employee_type"] == "Regular" and p.dept != EXEC_DEPT:
            dept = _clean_dept(st["department"])
            if dept in DEPARTMENTS:
                start_hc[dept] = start_hc.get(dept, 0) + 1
                pay.setdefault(dept, []).append(p.salary)
    rows = []
    for dept, (bu, _, _, _, _, growth) in DEPARTMENTS.items():
        avg = sum(pay.get(dept, [0])) / max(1, len(pay.get(dept, [])))
        plan_growth = growth + (0.03 if dept in ("Patient Support", "Clinical Operations") else 0)
        for mo in range(1, 13):
            hc = round(start_hc.get(dept, 0) * (1 + plan_growth * mo / 12))
            rows.append({"plan_year": 2026, "month": f"2026-{mo:02d}", "business_unit": bu, "department": dept,
                         "planned_headcount": hc, "planned_cost": round(hc * avg * LOADED_COST_FACTOR / 12, -2)})
    return rows


def build_dataset(seed: int = SEED) -> dict:
    """Run the simulation and return every table as a list of dicts (dates as ISO strings)."""
    sim = Sim(seed)
    sim.run()
    _STATE_CACHE.pop(id(sim), None)
    rng = StableRandom(seed + 1)
    job_rows = list(sim.job_rows)
    for row in rng.sample(sim.job_rows, 20):  # the extract repeats a few rows
        job_rows.append({**row, "row_id": len(job_rows) + 1})
    for row in rng.sample([x for x in job_rows if x["manager_id"]], 40):
        row["manager_id"] = ""
    job_rows.sort(key=lambda x: x["row_id"])
    workers = []
    for p in sim.people.values():
        workers.append({"employee_id": p.id, "first_name": p.first, "last_name": p.last,
                        "work_email": f"{p.first.lower()}.{p.last.lower()}.{p.id[1:]}@{EMAIL_DOMAIN}",
                        "gender": p.gender, "original_hire_date": iso(p.orig_hire),
                        "most_recent_hire_date": iso(p.hire), "termination_date": iso(p.term) if p.term else "",
                        "employee_type": p.etype, "hire_source": p.source or ""})
    reqs = []
    for q in sim.reqs:
        reqs.append({k: (iso(v) if isinstance(v, date) else v) for k, v in q.items() if not k.startswith("_")})
    apps = [{k: (iso(v) if isinstance(v, date) else v) for k, v in a.items()} for a in sim.apps]
    survey, population = _survey(sim)
    plan = _plan(sim)
    _STATE_CACHE.pop(id(sim), None)
    return {"as_of": AS_OF, "workers": workers, "job_history": job_rows, "compensation": sim.comp_rows,
            "pay_ranges": build_pay_ranges(), "performance": sim.perf_rows, "requisitions": reqs,
            "applications": apps, "survey_responses": survey, "survey_population": population,
            "headcount_plan": plan}
