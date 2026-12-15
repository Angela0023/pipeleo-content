# Narration for the three Pipeleo videos. Each video: list of scenes, each scene a list of sentences.

A_LONG = [
 ("hook", [
  "Right now, someone in your industry is emailing your best prospect.",
  "And so is someone else. And someone else.",
  "Not because your prospect is famous. Because everyone is working from the same list.",
 ]),
 ("lists", [
  "Most outbound campaigns start the same way.",
  "You open a large contact database, set a few filters, like industry, company size and job title, and export a list.",
  "It takes minutes. It feels efficient.",
  "But think about who else has access to that database.",
  "Your competitors use the same filters. Agencies use the same filters. Thousands of sales teams use the same filters.",
  "So the same decision-makers end up on hundreds of lists at once.",
 ]),
 ("inbox", [
  "Now picture that inbox.",
  "Every week, the same person receives a stream of emails that all sound alike.",
  "Quick question. Saw your company is growing. Do you have fifteen minutes?",
  "After a while, they stop reading. Not because your offer is bad, but because it arrives in a pile of identical messages.",
  "And there is a second problem. Databases go out of date.",
  "People change jobs, companies change direction, and some of the businesses that matter most to you are not in the database at all.",
 ]),
 ("pond", [
  "There is a simple principle in sales. The easiest place to win is where nobody else is competing.",
  "In outbound, that means finding the companies your competitors never see.",
  "Many good-fit businesses only show up when you look at their own website, an industry directory, or a business map.",
  "A local manufacturer with three shifts and forty-eight staff might never appear under the right filter. But its website tells you exactly who it is.",
  "Research like this is slower than exporting a list. That is the point.",
  "Your competitors are not doing it, so these prospects are not hearing the same pitch ten times a week.",
 ]),
 ("pipeleo", [
  "That is how Pipeleo builds every campaign.",
  "We don't buy or share lists.",
  "We research companies from live websites, public directories and business maps, based on buyer rules you approve.",
  "Every match comes with a saved quote and a link to the source, so you can see why it fits.",
  "We find the right decision-maker, verify the email address, and send carefully paced, relevant messages.",
  "When someone replies with interest, we hand them to your team.",
 ]),
 ("close", [
  "So before your next campaign, ask one question. Who else is emailing these people?",
  "If the answer is everyone, it's time for a different list.",
  "Visit Pipeleo dot com and book a call.",
  "We find your buyers. You take the warm calls.",
 ]),
]

B_LONG = [
 ("hook", [
  "You can write the perfect cold email, send it to the perfect prospect, and still get no reply.",
  "Not because they said no. Because they never saw it.",
  "It landed in spam.",
 ]),
 ("why", [
  "Email providers like Gmail and Outlook decide where every message goes.",
  "They look at who is sending it, whether that sender can be trusted, and how people react to it.",
  "A brand new domain that suddenly sends hundreds of emails looks exactly like a spammer.",
  "And once a domain earns a bad reputation, it can take weeks to recover.",
 ]),
 ("auth", [
  "So the work starts before a single email is sent.",
  "First, authentication. Three records in your domain settings prove that your emails really come from you.",
  "SPF lists the servers that are allowed to send email for your domain.",
  "DKIM adds a digital signature, so providers can tell the message wasn't changed on the way.",
  "And DMARC tells providers what to do with any email that fails those checks.",
  "Without them, many inboxes treat your messages as suspicious from the start.",
 ]),
 ("warmup", [
  "Second, warm-up.",
  "A new inbox is like a new employee. It has to earn trust before it gets responsibility.",
  "For twenty-one days, sending increases gradually, building a history of normal, healthy activity.",
  "Only then does real outreach begin.",
 ]),
 ("volume", [
  "Third, volume.",
  "We cap every inbox at fifteen emails a day, and add inboxes for more volume.",
  "That might sound small. But a few relevant emails that reach the inbox are worth more than hundreds that land in spam.",
  "Slow, steady sending protects your domain, and your brand.",
 ]),
 ("data", [
  "Fourth, clean data.",
  "Every email that bounces tells providers you don't really know who you're writing to.",
  "So we check each address against the mail server before anything is sent, instead of guessing.",
  "And when someone asks not to be contacted, we stop immediately.",
 ]),
 ("close", [
  "None of this shows up in a campaign report. But it decides whether your campaign has a chance at all.",
  "At Pipeleo, it's built into every campaign. Authenticated domains, a twenty-one day warm-up, fifteen sends a day per inbox, and verified emails.",
  "Then a person reviews every reply, and hands interested buyers to your team.",
  "Visit Pipeleo dot com and book a call.",
  "We find your buyers. You take the warm calls.",
 ]),
]

C_LONG = [
 ("hook", [
  "Hiring a lead generation agency can be one of the best decisions you make. Or one of the most expensive.",
  "From the outside, most agencies sound the same. More leads. More meetings. More revenue.",
  "So here are seven questions that show you what's really behind the promise.",
 ]),
 ("q1", [
  "Question one. Where do your lists come from?",
  "If the answer is a database export, your prospects are probably hearing the same pitch from many other companies.",
  "Look for an agency that researches companies, and can tell you exactly how.",
 ]),
 ("q2", [
  "Question two. How do you decide that a company is a good fit?",
  "Industry and company size are a start. But ask what evidence they look for, and whether you can see it for each company.",
 ]),
 ("q3", [
  "Question three. Who approves the targeting?",
  "You know your buyers better than anyone. A good agency agrees the buyer rules with you before searching, and checks unclear cases with you.",
 ]),
 ("q4", [
  "Question four. How do you protect deliverability?",
  "Ask about domain authentication, inbox warm-up, and daily sending limits.",
  "An agency that sends thousands of emails a day from a fresh domain can damage your reputation in a week.",
 ]),
 ("q5", [
  "Question five. How are email addresses verified?",
  "Guessed addresses bounce. And every bounce tells email providers to trust you a little less.",
 ]),
 ("q6", [
  "Question six. Who reads the replies, and what happens next?",
  "Replies are where the value is. Ask whether a person reviews them, how fast interested buyers reach your team, and how opt-outs are handled.",
 ]),
 ("q7", [
  "Question seven. What exactly are you promising?",
  "Be careful with guaranteed meeting numbers. A meeting with the wrong company is not a win.",
  "A better promise is transparency. You see every company, every message, and every result.",
 ]),
 ("close", [
  "If an agency can answer these seven questions clearly, you're in a good position. If it can't, keep looking.",
  "At Pipeleo, every answer is part of the process.",
  "We agree your buyer rules with you, research every company from live sources with proof of fit, verify every email, warm up every inbox, and review every reply.",
  "And you can follow it all in your own private workspace.",
  "Visit Pipeleo dot com and book a call.",
  "We find your buyers. You take the warm calls.",
 ]),
]

# Shorts: sentences reused from the long scripts (C has its own numbering for three questions).
def pick(long, idx):
    flat = [s for _, ss in long for s in ss]
    return [flat[i] for i in idx]

A_SHORT_IDX = [0, 1, 2, 6, 7, 8, 15, 16, 17, 19, 20, 21, 22, 23, 24, 29, 30]
B_SHORT_IDX = [0, 1, 2, 5, 7, 8, 9, 10, 11, 13, 15, 17, 18, 19, 23, 28, 29]
C_SHORT = [
  "Hiring a lead generation agency can be one of the best decisions you make. Or one of the most expensive.",
  "Before you sign, ask three questions.",
  "One. Where do your lists come from?",
  "If the answer is a database export, your prospects are probably hearing the same pitch from many other companies.",
  "Two. How do you protect deliverability?",
  "An agency that sends thousands of emails a day from a fresh domain can damage your reputation in a week.",
  "Three. What exactly are you promising?",
  "Be careful with guaranteed meeting numbers. A meeting with the wrong company is not a win.",
  "A better promise is transparency. You see every company, every message, and every result.",
  "Visit Pipeleo dot com and book a call.",
  "We find your buyers. You take the warm calls.",
]

if __name__ == "__main__":
    for name, L in (("A", A_LONG), ("B", B_LONG), ("C", C_LONG)):
        flat = [s for _, ss in L for s in ss]
        print(name, len(flat), "sentences", sum(len(s.split()) for s in flat), "words")
        for i, s in enumerate(flat): print(f"  {i:2d} {s}")
    for n, L, I in (("A", A_LONG, A_SHORT_IDX), ("B", B_LONG, B_SHORT_IDX)):
        p = pick(L, I); print(n, "short", sum(len(s.split()) for s in p), "words")
    print("C short", sum(len(s.split()) for s in C_SHORT), "words")

# ---------------- batch 2 (Dec 14) ----------------
D_LONG = [
 ("hook", [
  "Here's a cold email that looks perfectly fine.",
  "It introduces the company, explains the service, and asks for a call.",
  "And it almost never gets a reply. Not because it's rude, or too long. Because it asks the reader to believe too much at once.",
 ]),
 ("believe", [
  "Every reply starts with a small decision.",
  "Before someone answers you, they have to believe a few things.",
  "That they actually have the problem you mention. That you understand it. And that talking to you is worth their time.",
  "Each belief is a small hill. Most first emails ask the reader to climb all of them in ten seconds.",
  "So they don't climb any. They archive it.",
 ]),
 ("count", [
  "Try this with your own email. Count the things the reader has to accept before they can say yes.",
  "Your company is credible. Your service is different. They have this problem. And they should give you thirty minutes this week.",
  "That's four. In an email from a stranger.",
 ]),
 ("one", [
  "A better first email asks for one thing.",
  "Start with something you know is true about their business, like a new office, a role they're hiring for, or a system they just changed.",
  "Connect it to one problem that usually comes with it.",
  "Then ask a question they can answer in one line. Is this on your radar?",
  "That's one belief. Small enough to say yes to.",
  "The meeting can come later. The first job is only to start a conversation.",
 ]),
 ("proof", [
  "This only works if what you mention is real.",
  "If you guess, the reader can tell. If you checked, they can tell too.",
 ]),
 ("pipeleo", [
  "That's why every company Pipeleo contacts comes with proof. A saved quote and a link to the source, showing why it fits.",
  "So the first line of every email starts from something true.",
  "And a person reads every reply, so the conversation keeps going the right way.",
 ]),
 ("close", [
  "Before you send your next cold email, count the beliefs.",
  "If it's more than one, cut until it isn't.",
  "Visit Pipeleo dot com and book a call.",
  "We find your buyers. You take the warm calls.",
 ]),
]
D_SHORT_IDX = [0, 1, 2, 4, 5, 6, 7, 11, 12, 13, 14, 15, 22, 23, 24, 25]

E_LONG = [
 ("hook", [
  "Before Pipeleo sends a single email, every company has to pass one test.",
  "Can we prove, with evidence, that it's worth contacting?",
  "Not guess. Prove.",
 ]),
 ("rules", [
  "It starts with buyer rules.",
  "On a short call, you tell us who your best customers are, in plain English. Industry, size, location, and the reasons they buy.",
  "You approve those rules before any searching starts.",
 ]),
 ("search", [
  "Then we look for companies that match. Not in a bought database, but on live company websites, public directories and business maps.",
  "When a company looks like a match, we don't just add it to a list.",
 ]),
 ("evidence", [
  "We look for evidence. Something on their own website or listing that shows why they fit.",
  "A careers page hiring for the role your product supports. A new location. A service page describing the exact problem you solve.",
  "We save that quote, and a live link to where we found it.",
  "Now the match isn't an opinion. You can click and check it yourself.",
 ]),
 ("borderline", [
  "Some companies are close, but not clear.",
  "Those don't get emailed on a hunch. They go to you for a quick yes or no.",
 ]),
 ("person", [
  "Then we find the right decision-maker, and check their work email on the mail server.",
  "Each address gets a label. Proven, likely, accept-all, unknown, or bad. Bad addresses are never sent to.",
 ]),
 ("why", [
  "Why go to all this trouble?",
  "Because a company you can prove is relevant gets a better first email. And a better first email gets a real conversation.",
  "Every company we reject is an email that would have been ignored, bounced, or marked as spam.",
 ]),
 ("close", [
  "So here's a question for your own prospect list. Could you show the evidence for every company on it?",
  "If not, you're not prospecting. You're guessing.",
  "Visit Pipeleo dot com and book a call.",
  "We find your buyers. You take the warm calls.",
 ]),
]
E_SHORT_IDX = [0, 1, 2, 6, 8, 9, 10, 11, 12, 13, 19, 20, 21, 22]

F_LONG = [
 ("hook", [
  "Most companies sign up for outbound and then wait. And wait.",
  "Weeks go by before anything happens, and nobody can tell them why.",
  "Here's what the first fourteen days look like at Pipeleo, day by day.",
 ]),
 ("day1", [
  "Day one. One short call.",
  "We write down your buyer rules in plain English. Who you sell to, where they are, and what makes them a good fit.",
  "You approve them before we search.",
 ]),
 ("research", [
  "Days two to five. Research.",
  "We find matching companies on live websites, public directories and business maps.",
  "Each one comes with a saved quote and a link that shows why it fits. Borderline cases come to you.",
 ]),
 ("day5", [
  "Day five. You review the first batch in your own private workspace.",
  "You see every company, every piece of proof, and every contact. You approve, remove, or ask questions.",
 ]),
 ("warmup", [
  "Meanwhile, the sending side gets ready.",
  "Domains are checked for SPF, DKIM and DMARC, and inboxes are warmed up, so the first real emails land in the inbox, not in spam.",
 ]),
 ("day14", [
  "Day fourteen. Warmed sends go live.",
  "Never more than fifteen emails a day from each inbox, each one written from the evidence we found.",
 ]),
 ("replies", [
  "After that, a person reads every reply first.",
  "Opt-outs are stopped immediately. Interested buyers go straight to your team.",
  "And everything stays yours. The companies, the proof, the replies, and a CSV export whenever you want it.",
 ]),
 ("close", [
  "No black box. No waiting without knowing why.",
  "If your last outbound project felt like that, ask your next partner for their first fourteen days, in writing.",
  "Visit Pipeleo dot com and book a call.",
  "We find your buyers. You take the warm calls.",
 ]),
]
F_SHORT_IDX = [0, 1, 2, 3, 4, 6, 7, 9, 13, 14, 15, 16, 20, 21]

G_LONG = [
 ("hook", [
  "You need more sales conversations. So the obvious move is to hire someone to start them.",
  "A sales development rep. An SDR.",
  "But before you post the job, do the math. Because the salary is only the first line.",
 ]),
 ("cost", [
  "According to The Bridge Group's 2025 research, the median SDR's on-target earnings are about eighty thousand dollars a year in the US.",
  "Then add what the role needs to work. A contact database, sending tools, a CRM, and a manager's time.",
 ]),
 ("ramp", [
  "Next, time.",
  "The same research puts the average ramp at about three months. That's how long it typically takes before a new SDR is fully productive.",
  "And average tenure is under two years. So the clock starts again sooner than most people expect.",
 ]),
 ("hidden", [
  "Then there are the things no spreadsheet shows.",
  "Someone has to define who to target. Someone has to set up the domains and warm up the inboxes. Someone has to check that the lists are any good.",
  "In a small team, that someone is usually you.",
 ]),
 ("compare", [
  "Outsourcing looks different.",
  "You pay for a service instead of a hire. No recruiting, no ramp, and no starting over when someone leaves.",
  "But it only works if the partner does the parts you'd otherwise do yourself. Clear targeting, clean data, careful sending, and real replies passed to your team.",
 ]),
 ("when", [
  "So when does hiring make sense?",
  "When you already know exactly who to target, have messaging that works, and someone with time to manage the role.",
  "When you don't have those yet, an outside team can build them, and show you what works, before you commit to a full-time hire.",
 ]),
 ("pipeleo", [
  "That's the gap Pipeleo fills. We agree your buyer rules, research every company with proof, handle the sending setup, and pass interested buyers to your team.",
 ]),
 ("close", [
  "Either way, decide with the full math, not just the salary.",
  "Visit Pipeleo dot com and book a call.",
  "We find your buyers. You take the warm calls.",
 ]),
]
G_SHORT_IDX = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 18, 19, 20]

H_LONG = [
 ("hook", [
  "How much should you pay to win a new customer?",
  "Most businesses answer that question backwards.",
  "They start with what leads cost, instead of what a customer is worth.",
 ]),
 ("cac", [
  "Customer acquisition cost is simple. Everything you spend on sales and marketing, divided by the number of new customers it brings in.",
  "Spend ten thousand dollars, win five customers, and each one cost you two thousand.",
 ]),
 ("ltv", [
  "Lifetime value is the other side. How much profit a customer brings in over the whole time they stay with you.",
  "A customer who brings in one thousand dollars a month in profit and stays for two years is worth twenty-four thousand.",
 ]),
 ("ratio", [
  "Put the two together.",
  "A common guideline is that lifetime value should be at least three times what it cost to win the customer.",
  "In that example, you could afford up to eight thousand dollars to win one customer, and still be in a healthy place.",
  "Suddenly, a lead that costs a few hundred dollars doesn't look expensive at all. If it leads to the right customer.",
 ]),
 ("trap", [
  "Here's the trap.",
  "When businesses only chase cheaper leads, they often get cheaper customers. Smaller deals, more churn, more work.",
  "The cost per lead goes down. The value per customer goes down faster.",
 ]),
 ("fix", [
  "The better question is not, how do I get cheaper leads?",
  "It's, how do I reach more of the customers who are worth the most?",
  "Look at your best customers. What do they have in common? Then go find more companies exactly like them.",
 ]),
 ("pipeleo", [
  "That's how Pipeleo targets. Your buyer rules come from your best customers, and every company we contact comes with proof that it fits.",
 ]),
 ("close", [
  "Work out your numbers this week. What a customer is worth, and what you can afford to win one.",
  "Then spend like it.",
  "Visit Pipeleo dot com and book a call.",
  "We find your buyers. You take the warm calls.",
 ]),
]
H_SHORT_IDX = [0, 1, 2, 3, 5, 7, 8, 9, 10, 14, 15, 16, 20, 21]

I_LONG = [
 ("hook", [
  "If you run an IT services company, your next client might already be telling you they need help.",
  "Not in a database. On their own website.",
  "Here are five examples of buyers hiding in plain sight, and how Pipeleo would find them.",
 ]),
 ("note", [
  "These are example companies, with names hidden, to show the kind of evidence we look for.",
  "First, the buyer rules. Say you're a managed IT provider serving offices with twenty to two hundred staff, within driving distance.",
 ]),
 ("one", [
  "Buyer one. An accounting firm with sixty people, announcing a second office on its news page.",
  "A new office means new networks, new devices, and new security questions. Usually right now.",
 ]),
 ("two", [
  "Buyer two. A dental group with six clinics, hiring an IT coordinator.",
  "When a company hires one person to handle IT, there's often no IT team behind them. That person may welcome a partner.",
 ]),
 ("three", [
  "Buyer three. A law firm whose careers page lists a job that includes helping staff with computers and phones.",
  "IT is a side task for someone with another full-time job. That's a gap a managed provider fills.",
 ]),
 ("four", [
  "Buyer four. A manufacturer posting that it's moving to a new cloud-based system next year.",
  "Big migrations create projects, and projects need hands.",
 ]),
 ("five", [
  "Buyer five. A medical practice launching an online patient portal.",
  "More systems, more data, and more pressure to keep it all secure.",
 ]),
 ("proof", [
  "None of these companies would show up under a simple filter. But each one has a reason to talk to an IT partner, written in its own words.",
  "For every match, we save the quote and the link, so you can check it before a single email is sent.",
  "Then we find the right decision-maker, verify the address, and write a first line based on that evidence.",
 ]),
 ("close", [
  "That's what finding buyers looks like. Not more contacts. Better reasons to reach out.",
  "Want to see five real companies we would target for your IT business?",
  "Visit Pipeleo dot com and book a call.",
  "We find your buyers. You take the warm calls.",
 ]),
]
I_SHORT_IDX = [0, 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 20, 21]

J_LONG = [
 ("hook", [
  "Some lead generation agencies promise a number. Twenty meetings a month, guaranteed.",
  "It sounds safe. You only pay for results.",
  "So why does Pipeleo refuse to make that promise?",
 ]),
 ("why", [
  "Because a guaranteed meeting count changes what the agency works for.",
  "When the target is a number, the easiest way to hit it is to lower the bar.",
  "Book anyone who says yes. Stretch the definition of a good fit. Fill the calendar.",
 ]),
 ("cost", [
  "Your sales team then spends its week on calls with companies that were never going to buy.",
  "The meeting count goes up. Your pipeline doesn't.",
 ]),
 ("instead", [
  "So here's what we promise instead.",
  "First, rules you approve. You decide who counts as a good fit, before we search.",
  "Second, proof you can check. Every company comes with a saved quote and a link to the source.",
  "Third, careful sending. Authenticated domains, warmed inboxes, and never more than fifteen emails a day from each inbox.",
  "Fourth, every reply read by a person, and every interested buyer passed straight to your team.",
  "And fifth, nothing hidden. Your companies, proof and replies stay yours, in your own workspace, with a CSV export.",
 ]),
 ("check", [
  "You don't have to take our word for any of it.",
  "Ask for a sample. Look at the companies, the evidence, and the contacts. Then decide.",
 ]),
 ("question", [
  "And whichever agency you talk to, ask one question. What happens when the guaranteed number gets hard to reach?",
  "The answer will tell you what they're really working for.",
 ]),
 ("close", [
  "A promise you can check is worth more than a number you can't.",
  "Visit Pipeleo dot com and book a call.",
  "We find your buyers. You take the warm calls.",
 ]),
]
J_SHORT_IDX = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 18, 19, 20]
