# Main lead form: build spec (Gravity Forms)

The live forms show Gravity Forms markup. Edit the existing form on /free-marketing-audit/ and the homepage/home services forms (#bs-form). Do not create a new form ID unless the entries feed (CRM/Zapier/notification) is re-pointed too.

Two pages. Page 1 is the old form, so nobody bails on the extra questions before we have their contact info.

## Page 1: Contact (button: "Next: 5 quick questions")
| Field | Type | Required |
|---|---|---|
| Name | Name (first, last) | Yes |
| Company name | Single line | Yes |
| Phone | Phone | Yes |
| Email | Email | Yes |
| Company website | Website | No |

## Page 2: Your business (button: "Get my fix-first plan")
| Field | Type | Choices | Required |
|---|---|---|---|
| Trade | Drop down | HVAC / Plumbing / Roofing / Electrical / Garage doors / Other home services / Healthcare practice / Something else | Yes |
| Annual revenue | Radio | Under $2M / $2M to $5M / $5M to $10M / $10M to $30M / Over $30M | Yes |
| Trucks or techs in the field | Radio | 1 to 5 / 6 to 15 / 16 to 30 / 31 to 60 / More than 60 | Yes |
| CRM or field service software | Drop down | ServiceTitan / Housecall Pro / Jobber / FieldEdge / Successware / Service Fusion / Other / None yet | Yes |
| Monthly ad spend | Radio | Not running ads / Under $2,500 / $2,500 to $5,000 / $5,000 to $15,000 / Over $15,000 | Yes |
| Anything we should know? | Paragraph | | No |

## Hidden fields
| Field | Source |
|---|---|
| program | Allow dynamic population, parameter `program` (filled by the Section 2 tier buttons: essential / deluxe / premium) |
| source_page | Embed URL merge tag |

## Conditional logic
- Trade = Healthcare practice: hide Trucks/techs and CRM. Confirmation sends them to /who-we-help/healthcare/#bs-form copy ("Thanks. Our healthcare team will reach out.").
- Trade = Something else: hide Trucks/techs and CRM.

## Routing (notifications, no extra work for Brandon)
- Revenue $2M to $30M AND trade is a home services trade: notify [CONFIRM: who gets qualified home services leads] with subject "Qualified: {Trade}, {Annual revenue}, {Trucks or techs}".
- Revenue Under $2M: notify [CONFIRM: who handles small-business leads] (or the same person, flagged "Under $2M").
- Healthcare: notify [CONFIRM: healthcare lead owner].
- Any value in `program`: add "Clicked {program}" to the subject.

## Confirmation (page, not message)
"Got it. [CONFIRM: who] will reach out within [CONFIRM: response time] with your fix-first plan. Want to skip the back and forth? Pick a time below." Then the booking embed.
