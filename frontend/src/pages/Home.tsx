import type { Evidence } from '../App'
import { Anatomy } from '../components/Anatomy'
import { Link } from '../components/Navigation'
import { Readout } from '../components/Readout'

export function Home({ evidence }: { evidence: Evidence }) {
  const pilot = evidence.status === 'ready' && !evidence.report.synthetic
    ? evidence.report.cohorts.find(cohort => cohort.name === 'japan-2026-pilot') : undefined
  return <>
    <section className="hero">
      <div className="intro">
        <h1>Check a link<br /><em>for phishing.</em></h1>
        <p>See whether the structure of a web address resembles known phishing links.</p>
        <Link className="action" href="/checker">Check a URL <span aria-hidden="true">→</span></Link>
        <small><span aria-hidden="true" className="offline-dot" />Only the address is analyzed.</small>
      </div>
      <Anatomy />
    </section>
    <section className="evidence-strip" aria-label="Research overview">
      <div><h2>{pilot ? 'Japanese pilot results' : 'Model evaluation'}</h2>
        <Link className="text-link" href="/research">Explore the research <span aria-hidden="true">→</span></Link></div>
      {pilot ? <>
        <Readout value={pilot.overall.true_positives} total={pilot.overall.phishing} label="Phishing links detected" />
        <Readout value={pilot.overall.false_positives} total={pilot.overall.legitimate} label="Legitimate links flagged" />
      </> : <p className="evidence-description">See how the model performed on held-out URLs and independent samples.</p>}
    </section>
  </>
}
