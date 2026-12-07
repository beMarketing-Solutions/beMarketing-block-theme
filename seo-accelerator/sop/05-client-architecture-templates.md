# Client Architecture Templates

Starting points for the Architect step. Each is a candidate map, not a build list. A page gets built only when it passes the five gate questions in the SOP: distinct intent, the client offers it, there is proof or local content, it will have links, and there is a measure.

How to use: copy the template for the client's trade, delete what they do not offer, mark each remaining page as Exists / Refresh / New / Hold, and attach it to the keyword-to-page map.

## Rules for every template

- **Hub** = a broad service category. **Spoke** = one service under it. **Support** = an article that answers a question and links to a spoke.
- Repair, installation or replacement, and maintenance are usually three distinct intents. Split them when the client wants all three kinds of work.
- "Emergency" gets its own page only if the client truly offers after-hours service and the page says something the repair page does not.
- Location pages are built only for towns where the client has completed jobs, reviews from that town, and something local to say.
- Every spoke links up to its hub and across to its siblings. Every support article links to exactly one primary spoke.
- Proof goes on the spoke it proves: job stories, reviews that mention the service, technician credentials.

---

## HVAC contractor

```
Home
+-- Air Conditioning (hub)
|   +-- AC Repair
|   +-- AC Installation and Replacement
|   +-- AC Maintenance / Tune-Up
|   +-- Ductless Mini-Splits            (if offered)
|   +-- Emergency AC Repair             (only if distinct)
+-- Heating (hub)
|   +-- Furnace Repair
|   +-- Furnace Installation and Replacement
|   +-- Heat Pump Services
|   +-- Boiler Services                 (if offered)
|   +-- Heating Maintenance
+-- Indoor Air Quality (hub)
|   +-- Air Purification
|   +-- Humidifiers and Dehumidifiers
|   +-- Air Filtration
|   +-- Duct Cleaning                   (if offered)
+-- Maintenance Plans / Membership
+-- Commercial HVAC                     (if offered, own hub)
+-- Financing
+-- Service Areas (index)
|   +-- [Town] HVAC Services            (only with local proof)
+-- Reviews
+-- About / Our Team
```

Support articles, mapped to a spoke:

| Article | Links to |
|---|---|
| Why is my AC blowing warm air? | AC Repair |
| How much does AC repair cost in [area]? | AC Repair |
| Should I repair or replace my air conditioner? | AC Installation and Replacement |
| What size AC do I need? | AC Installation and Replacement |
| How often should I service my AC? | AC Maintenance |
| Furnace not turning on: what to check first | Furnace Repair |
| Heat pump vs furnace in [climate] | Heat Pump Services |
| Is a maintenance plan worth it? | Maintenance Plans |

Seasonal note: build and refresh cooling pages in winter and heating pages in summer.

---

## Plumbing contractor

```
Home
+-- Plumbing Repair (hub)
|   +-- Leak Detection and Repair
|   +-- Pipe Repair and Repiping
|   +-- Toilet Repair and Installation
|   +-- Faucet and Fixture Repair
|   +-- Emergency Plumbing              (only if truly 24/7)
+-- Drains and Sewers (hub)
|   +-- Drain Cleaning
|   +-- Sewer Line Repair and Replacement
|   +-- Camera Inspection
|   +-- Hydro Jetting
+-- Water Heaters (hub)
|   +-- Water Heater Repair
|   +-- Water Heater Installation
|   +-- Tankless Water Heaters
+-- Water Quality                       (if offered)
|   +-- Water Softeners
|   +-- Filtration
+-- Sump Pumps and Basement
+-- Gas Line Services                   (if licensed)
+-- Commercial Plumbing                 (if offered, own hub)
+-- Service Areas, Financing, Reviews, About
```

| Article | Links to |
|---|---|
| Why does my drain keep clogging? | Drain Cleaning |
| Signs your sewer line needs repair | Sewer Line Repair |
| How long does a water heater last? | Water Heater Installation |
| Tank vs tankless: which is right for my home? | Tankless Water Heaters |
| What to do when a pipe bursts | Emergency Plumbing |
| How much does repiping cost? | Pipe Repair and Repiping |

Note: the high-ticket work is water heaters, sewer and repipe. Those spokes get the most depth and the most proof.

---

## Roofing and exteriors contractor

```
Home
+-- Roof Replacement (hub)
|   +-- Asphalt Shingle Roofing
|   +-- Metal Roofing
|   +-- Slate / Tile / Cedar            (if offered)
|   +-- Flat Roofing                    (if offered)
+-- Roof Repair (hub)
|   +-- Leak Repair
|   +-- Storm and Hail Damage
|   +-- Emergency Tarping               (if offered)
+-- Roof Inspection
+-- Siding (hub)                        (if offered)
|   +-- Vinyl, Fiber Cement, etc.
+-- Windows and Doors                   (if offered)
+-- Gutters
+-- Commercial Roofing                  (if offered, own hub)
+-- Project Gallery (filterable by service, material, town)
|   +-- Individual project pages
+-- Financing
+-- Warranties and Certifications
+-- Service Areas, Reviews, About
```

| Article | Links to |
|---|---|
| How much does a new roof cost in [area]? | Roof Replacement |
| Repair or replace: how to tell | Roof Repair and Roof Replacement |
| Metal vs asphalt roofing | Metal Roofing |
| How long does a roof last? | Roof Inspection |
| What to do after hail damage | Storm and Hail Damage |
| Does insurance cover roof replacement? | Storm and Hail Damage |

Note: roofing is a research-heavy purchase. Project pages are the proof. Each one names the town, the material, the problem and the result, and links to its service page.

---

## Electrical contractor

```
Home
+-- Electrical Repair (hub)
|   +-- Troubleshooting and Repairs
|   +-- Outlets, Switches and Wiring
|   +-- Emergency Electrician           (only if truly 24/7)
+-- Panels and Upgrades (hub)
|   +-- Panel Upgrades and Replacement
|   +-- Whole-Home Rewiring
|   +-- Surge Protection
+-- EV Charger Installation
+-- Generators (hub)
|   +-- Generator Installation
|   +-- Generator Maintenance and Repair
+-- Lighting
|   +-- Indoor / Recessed
|   +-- Outdoor and Landscape
+-- Smart Home and Low Voltage          (if offered)
+-- Commercial Electrical               (own hub, separate audience)
+-- Service Areas, Financing, Reviews, About
```

| Article | Links to |
|---|---|
| Signs you need a panel upgrade | Panel Upgrades |
| How much does EV charger installation cost? | EV Charger Installation |
| What size generator do I need? | Generator Installation |
| Why do my breakers keep tripping? | Troubleshooting and Repairs |
| Is knob-and-tube wiring dangerous? | Whole-Home Rewiring |

Note: keep residential and commercial apart. Different buyer, different pages, different calls to action.

---

## Healthcare practice

```
Home
+-- Conditions We Treat (hub)
|   +-- [Condition] pages
+-- Treatments and Services (hub)
|   +-- [Treatment / procedure] pages
+-- Specialties / Service Lines         (for multi-specialty groups, one hub each)
+-- Providers (index)
|   +-- Individual provider profiles
+-- Locations (index)
|   +-- Individual location pages       (one per physical office, real NAP, hours, providers)
+-- New Patients
|   +-- Insurance Accepted
|   +-- Forms and What to Expect
+-- Request an Appointment
+-- Patient Stories                     (with consent)
+-- About
```

| Article | Links to |
|---|---|
| When should I see a [specialist] for [symptom]? | Condition page |
| What to expect from [procedure] | Treatment page |
| [Treatment A] vs [Treatment B] | Treatment pages |
| How long is recovery from [procedure]? | Treatment page |

Healthcare rules on top of the standard ones:
- Medical content is reviewed by a named clinician and shows the reviewer and the date.
- No outcome promises. No before-and-after claims without the client's compliance sign-off.
- Patient stories and photos need written consent on file.
- Conditions link to treatments and treatments link to providers and locations. A patient should get from symptom to appointment in three clicks.
- One location page per real office. Never invent locations.
- No patient information in any tool, prompt or tracking parameter.

---

## Marketing agency (the beMarketing model)

```
Home
+-- Industry hub (Home Services)
|   +-- Trade pillar (HVAC Marketing)
|   |   +-- Trade x service spokes (HVAC SEO, HVAC Google Ads, ...)
|   +-- Cross-trade service pages (Home Services SEO, ...)
+-- Industry hub (Healthcare)
+-- Case studies (one per client, linked from every spoke they prove)
+-- Pricing
+-- Blog (every post assigned to one commercial page)
```

A trade-by-service spoke is built only when a named case study exists for that trade and service.

---

## Architecture map checklist

Before the map is approved:

- [ ] Every service the client wants more of has a page or a planned page
- [ ] No two pages target the same primary keyword
- [ ] Every "New" page has passed the five gate questions
- [ ] Every "Hold" has a note saying what would unlock it
- [ ] Existing URLs are preserved unless there is a measured reason
- [ ] Location pages are limited to towns with real local content
- [ ] Every support article has one primary destination
- [ ] The client has seen it and agreed
