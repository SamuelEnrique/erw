export const meta = {
  name: 'c1007-fresh-readers',
  description: 'Three fresh readers a page (a venture partner, a graduate student, a grid engineer), each alone, seeing only the new words',
  phases: [{ title: 'Read', detail: 'one reader, one page, one file' }],
}
const WHO = {
  partner: 'a partner at a venture capital firm. You back software and infrastructure companies, a few of them in energy. You know the words of business and finance well, and the common energy words only by ear. Someone sent you this link, and you are on your phone between two meetings.',
  student: 'a graduate student in history, with no schooling in energy or engineering. You read the charts in a newspaper without trouble. A classmate sent you this link for a seminar on American infrastructure.',
  engineer: 'a power engineer with fifteen years at a grid operator, first in the control room and then in planning. You know what each term means exactly, you dislike loose words and wrong units, and you have seen many energy websites get them wrong. A colleague posted this link.',
}
const quoted = (what) => ({
  type: 'array', maxItems: 6, description: what,
  items: { type: 'object', additionalProperties: false, required: ['quote', 'why'], properties: { quote: { type: 'string' }, why: { type: 'string' } } },
})
const ANSWER = {
  type: 'object', additionalProperties: false,
  required: ['purpose', 'click', 'why', 'after_first', 'not_understood', 'wrong', 'tone', 'one_change'],
  properties: {
    purpose: { type: 'string', description: 'What is this page for? One sentence, in your own words, not a copy of its words.' },
    click: { type: 'boolean', description: 'Would you click: stay on this page and try it?' },
    why: { type: 'string', description: 'Why, or why not. One or two sentences.' },
    after_first: { type: 'string', description: 'What do you expect to see once you have done what it says to try first? One sentence.' },
    not_understood: quoted('Words or sentences you still do not understand after reading its own definitions.'),
    wrong: quoted('Anything you believe is false, or that would mislead a reader. Give the right words when you know them.'),
    tone: quoted('Anything that sounds like an advertisement, a machine, a lecture or a joke that falls flat.'),
    one_change: { type: 'string', description: 'The one change that would most make you stay. One sentence.' },
  },
}
const prompt = (who, file) => `You are ${WHO[who]}

Open this one file with the Read tool, and nothing else: ${file}
It holds the words of one page of a website you have never seen: the title, the sentence under it, the first thing to try, the labels of its buttons, its definitions and its messages. The charts and tables are not in it. Do not open another file, search, or look anything up: a stranger could not.

A stranger gives a page ten seconds. Read it as the person you are would: the title, the sentence under it, what to try first, then the rest. Then answer as that person, in that person's words. Be honest and specific. Do not be polite, and do not invent a fault: an empty list is a good answer when nothing is wrong. That the charts are missing here is not a fault of the page.${who === 'engineer' ? ' A definition that is simple and true may stand; one that is false may not, and then give the right words.' : ''}`

phase('Read')
const jobs = args.pages.flatMap((p) => Object.keys(WHO).map((w) => ({ page: p, who: w })))
const got = await parallel(jobs.map((j) => () =>
  agent(prompt(j.who, `${args.dir}\\${j.page}.txt`), { label: `${j.page}:${j.who}`, phase: 'Read', schema: ANSWER, agentType: 'Explore' })
    .then((a) => (a ? { ...j, ...a } : { ...j, none: true }), (e) => ({ ...j, none: true, error: String(e && e.message) }))))
const missing = got.filter((g) => !g || g.none).map((g) => g && `${g.page}:${g.who}`)
log(`${got.length - missing.length} of ${jobs.length} readers answered${missing.length ? `; none from ${missing.join(', ')}` : ''}`)
return { round: args.round, asked: jobs.length, missing, answers: got.filter((g) => g && !g.none) }
