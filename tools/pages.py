import re,json,html,os,datetime
ROOT='/mnt/user-data/outputs/Civic_Landing_Cloudflare_Site_v20'; R=ROOT+'/record'
src=open(R+'/open-questions.html').read()
L=src.split('\n'); ni=[i for i,l in enumerate(L) if 'record-subnav' in l][0]
head='\n'.join(L[:ni]); nav=re.sub(r' class="on"',' class=""',L[ni]).replace('<details class="rs-g on">','<details class="rs-g">')
tail=src[src.find('</main>'):]
def page(fn,title,desc,body,og='social-preview.png'):
    h=head
    h=re.sub(r'<title>.*?</title>',f'<title>{html.escape(title)} | Civic Landing</title>',h,flags=re.S)
    h=re.sub(r'(<meta name="description" content=")[^"]*"',lambda m:m.group(1)+html.escape(desc)+'"',h)
    h=re.sub(r'(<meta property="og:description" content=")[^"]*"',lambda m:m.group(1)+html.escape(desc)+'"',h)
    h=re.sub(r'(<meta property="og:title" content=")[^"]*"',lambda m:m.group(1)+html.escape(title)+' | Civic Landing"',h)
    h=re.sub(r'(<link rel="canonical" href=")[^"]*"',lambda m:m.group(1)+'https://civiclanding.com/record/'+fn+'"',h)
    h=re.sub(r'(<meta property="og:url" content=")[^"]*"',lambda m:m.group(1)+'https://civiclanding.com/record/'+fn+'"',h)
    open(R+'/'+fn,'w').write(h+'\n'+nav+'\n'+body+'\n'+tail)
def a(u,t): return f'<a href="{u}" rel="noopener">{t}</a>'
NHI='https://www.newhavenindependent.org/2026/09/23/12-month-pause-approved-for-data-center-development/'
HBJ='https://hartfordbusiness.com/article/new-haven-weighs-12-month-moratorium-on-data-center-development/'
CTM='https://ctmirror.org/2026/10/25/data-centers-artificial-intelligence-ct/'
HUB='https://ctmirror.org/2026/10/07/quantumct-innovation-hub-new-haven-101-college/'
NSF='https://news.yale.edu/2026/07/14/major-nsf-award-turbocharge-quantum-tech-innovation-conn'
QCI='https://news.yale.edu/2026/01/23/quantum-circuits-550-million-sale-brings-tech-success-and-jobs-new-haven'
YCRC='https://docs.ycrc.yale.edu/clusters/data-center-migration'
YHPC='https://news.yale.edu/2025/02/26/yale-grows-capacity-high-performance-computing-ai-related-research'
UI='https://portal.ct.gov/-/media/csc/forecast/2026/2026-02-27--ui-report-on-loads-and-resources-f-2026.pdf?rev=cdc107fb50d0477baf27178987f87608&hash=89D0F4BB70763B3F635180FFB86DF5C4'
DOE='https://www.energy.gov/cmei/vehicles/us-atlas-electric-distribution-system-hosting-capacity-maps'
OLR='https://www.cga.ct.gov/2021/ba/pdf/2021HB-06514-R00-BA.pdf'
TRU='https://ctmirror.org/2026/09/11/trumbull-ai-data-center-moratorium/'
ES='https://www.newhavenct.gov/Home/Components/News/News/604/144'
ED='https://www.newhavenct.gov/government/departments-divisions/economic-development-administration/current-initiatives'
MR='https://newhavenct.gov/government/departments-divisions/city-plan/plans-projects/mill-river-mdp'
NBC='https://www.nbcconnecticut.com/news/local/city-of-new-haven-begins-demolition-of-9-buildings-former-weapons-manufacturer/3612108/?amp=1'
DCM='https://www.datacentermap.com/usa/connecticut/new-haven/'
body=f'''<p class="eyebrow"><a href="../#research">Research · The Regional Record</a> · City file</p>
<h1>New Haven: twelve months <em>to write the rule.</em></h1>
<p class="sub">On September 22, 2026, the Board of Alders paused new data centers for a year and exempted quantum and life sciences research. The pause buys time to replace a zoning definition written for the mainframe. This page sets out what the city decided, what its code says today, what is known about its power, and what remains open.</p>
<div class="stats"><div class="stat"><b>12 months</b><span>pause on new data centers</span></div><div class="stat"><b>Unanimous</b><span>Board of Alders, September 22, 2026</span></div><div class="stat"><b>6 months</b><span>for a working group to recommend zoning standards</span></div><div class="stat"><b>0</b><span>data center proposals on file with the city</span></div></div>
<div class="note"><b>What this page is.</b> A sourced file for New Haven's officials, residents, and technology community. Civic Landing takes no position on what the city should permit. Where a fact comes from one outlet or from a document the Record has not read in full, the page says so.</div>

<h2 id="decided">What the Board of Alders decided</h2>
<p>The Board of Alders approved a year-long moratorium on new data centers on Tuesday, September 22, 2026. Every alder present voted for it, the {a(NHI,"New Haven Independent reported")}. Majority Leader Richard Furlow, who chairs the Legislation Committee, wrote the measure and drew on pauses adopted in Groton and West Haven.</p>
<p>As introduced, the ordinance bars city departments from accepting or approving applications for new data centers, or for conversions of existing properties into data centers, for 12 months. The Department of Economic Development convenes a working group with six months to recommend zoning standards ({a(HBJ,"Hartford Business Journal")}, describing the proposal before adoption).</p>
<p>City officials told the Independent that New Haven has seen no bids to build an AI data center. City Plan Director Laura Brown said her department will use the year to decide whether the zoning rules need updating for the scale and resource use of modern data centers.</p>
<div class="tablewrap"><table class="kvt"><tbody>
<tr><th scope="row">Approved</th><td>September 22, 2026, by all alders present</td></tr>
<tr><th scope="row">Term</th><td>12 months</td></tr>
<tr><th scope="row">Estimated end</th><td>September 2027. An estimate: the term counted from approval. The Record has not confirmed the effective date or read the enrolled ordinance.</td></tr>
<tr><th scope="row">Working group</th><td>Convened by Economic Development; six months to recommend standards, which would fall in spring 2027</td></tr>
<tr><th scope="row">Covers</th><td>New data centers and conversions of existing buildings (as introduced)</td></tr>
<tr><th scope="row">Exempt</th><td>Quantum computing and life sciences research facilities tied to the city's Innovation Cluster</td></tr>
</tbody></table></div>

<h2 id="exception">The quantum exception</h2>
<p>The ordinance exempts, in its own words as quoted by the Independent, &ldquo;quantum computing or life sciences research facilities associated with the New Haven Quantum and Life Sciences Innovation Cluster.&rdquo; That is a category tied to a named state-funded district along the former Route 34 corridor. It is not a single building.</p>
<p>Economic Development Administrator Mike Piscitelli told the Independent that city staff proposed the exception out of caution, so the pause would not stall quantum projects by accident. Carter Winstanley, the developer of a planned quantum building at 2 Church Street, told the paper that the machine planned there differs from an AI data center in both computing scale and floor area: one or a few quantum computers, in about a tenth of the space.</p>
<p>What the cluster is, from published sources:</p>
<ul>
<li><b>QuantumCT hub, 101 College Street.</b> A 4,500 square foot center for researchers, students, and entrepreneurs on the first floor, opened October 6, 2026 ({a(HUB,"CT Mirror / New Haven Independent")}).</li>
<li><b>Funding.</b> The state committed $50.5 million to the New Haven corridor within a $121 million quantum pledge. The National Science Foundation awarded QuantumCT $15 million over two years, with up to $160 million possible over a decade ({a(NSF,"Yale News, July 14, 2026")}). QuantumCT is led by the University of Connecticut in partnership with Yale.</li>
<li><b>Quantum Circuits, 25 Science Park.</b> A Yale spin-off with about 65 staff, bought by D-Wave for $550 million ({a(QCI,"Yale News, January 23, 2026")}).</li>
<li><b>2 Church Street.</b> A third building, approved, where companies would be housed.</li>
</ul>
<p>No source the Record has read gives an electrical figure for any of these facilities.</p>

<h2 id="zoning">What the zoning code says today</h2>
<p>New Haven's code has no term for a data center. It regulates a &ldquo;data processing center or services,&rdquo; which it defines around a mainframe computer, according to the Independent's account of the code. Under that definition:</p>
<ul>
<li>The use is prohibited in most of the city.</li>
<li>It is allowed as of right, with no special permit, in light and heavy industrial zones. Those zones cover parts of the Annex, Fair Haven, Quinnipiac Meadows, Mill River, and the Hill, and small parcels in Dixwell and Newhallville.</li>
<li>It is also allowed in the transit-oriented zone at Union Station.</li>
</ul>
<p>The definition draws no line by size. A room of servers for a local business and a campus drawing hundreds of megawatts are the same use. When the pause ends, that is the rule that returns unless the city replaces it.</p>

<h2 id="choices">What other places wrote</h2>
<p>The city has three broad paths: let the old definition stand, prohibit the use, or write a rule that treats sizes differently. Of the 49 local measures the Record counts as adopted across New England and New York, nine draw any line by size. Some of them:</p>
<div class="tablewrap"><table><thead><tr><th>Place</th><th>Line</th></tr></thead><tbody>
<tr><td>Mansfield, Massachusetts</td><td>2 MW or less by special permit in business and industrial zones; larger prohibited</td></tr>
<tr><td>Northborough, Massachusetts</td><td>5 MW or less at full build-out, by special permit in the industrial district</td></tr>
<tr><td>East Fishkill, New York</td><td>Under 20 MW is exempt if ancillary to an existing or permitted use</td></tr>
<tr><td>Tonawanda, New York</td><td>Applies at 20 MW or more of peak demand</td></tr>
<tr><td>South Burlington, Vermont</td><td>Tiers by floor area: 5,000 square feet or less is not a data center; over 20,000 prohibited (as reported)</td></tr>
<tr><td>Trumbull, Connecticut</td><td>Two-year pause that excludes upgrades to one existing facility, whose applicant agreed to no increase in electrical draw beyond the site's existing capacity ({a(TRU,"CT Mirror")})</td></tr>
</tbody></table></div>
<p><a class="text-link" href="data-workshop.html">The full table of definitions, and a model bylaw for computing between 0.5 and 10 MW <span aria-hidden="true">→</span></a></p>

<h2 id="compute">Where New Haven's computing runs now</h2>
<p>Yale's research computing is leaving its own data center. The Yale Center for Research Computing is moving from the Yale West Campus Data Center to the Massachusetts Green High Performance Computing Center in Holyoke, in phases that run through early 2027 ({a(YCRC,"YCRC documentation, updated February 2, 2026")}). Yale has projected 1,500 to 2,000 graphics processors at Holyoke for a regional AI hub ({a(YHPC,"Yale News, February 2025")}).</p>
<p>Holyoke is a city with its own electric utility and a hydroelectric dam. The computing center there is <a href="worked-ma-holyoke-mghpcc-2012.html">one of the cases in What Worked</a>.</p>
<p>Inside the city, a public directory lists one colocation facility, at 54 Meadow Street, with 13,294 square feet ({a(DCM,"Data Center Map")}, a directory listing with no power figure).</p>

<h2 id="power">What is known about the power</h2>
<p>United Illuminating serves New Haven. Its March 2026 forecast report to the Connecticut Siting Council says ({a(UI,"UI Report on Loads and Resources")}):</p>
<ul>
<li>Sales, adjusted for weather, fell 6.2 percent over the prior decade.</li>
<li>Peak load in normal weather is forecast to rise 11 percent between 2026 and 2035, which the report ties to electric vehicles and heat pumps.</li>
<li>New large customer loads are considered separately. The report does not mention data centers.</li>
<li>Three transmission lines in New Haven use what the utility calls obsolete fluid-filled cable, and the report describes downtown as a congested urban area.</li>
<li>A floodwall is planned around the Grand Avenue switching station and Mill River substation, estimated at $61 million.</li>
</ul>
<p>These are utility statements about the whole system. None says how much new load any New Haven substation can serve. The federal {a(DOE,"atlas of utility capacity maps")} lists United Illuminating maps for generation and for electric vehicle charging; the Record has not found one that states capacity for new commercial load in the city.</p>
<p>New Haven Harbor Station, an operating power plant on the east shore, and English Station, the closed plant on Ball Island that the city has proposed to buy for a waterfront park ({a(ES,"city release")}), are generators. A generator's size is not a measure of what the local wires can deliver to a new customer.</p>

<h2 id="places">Buildings with an industrial past</h2>
<ul>
<li><b>Mill River district.</b> A 2013 study estimated that more than 38 percent of the district's land was vacant or underused ({a(MR,"City Plan")}). The city is preparing 198 River Street for commercial or light industrial use and selecting developers for 100 and 142 River Street ({a(ED,"Economic Development")}).</li>
<li><b>Science Park.</b> Demolition of the last nine former Winchester factory buildings began in July 2025 with $10.8 million from the state; developers committed to at least 100 housing units or 100,000 square feet of lab space ({a(NBC,"NBC Connecticut")}).</li>
<li><b>Sports Haven.</b> Alder Adam Marchand cited the demolished 70,000 square foot building on Long Wharf as the kind of site that could in theory hold a small data center ({a(NHI,"New Haven Independent")}).</li>
</ul>
<p>The Record has found no public electrical record for any closed industrial user in New Haven. Across seven states, <a href="watts.html">2 of 81 such sites</a> have one.</p>

<h2 id="state">The state layer</h2>
<p>Connecticut's 2021 data center law waives sales and use taxes and local property taxes for qualified projects, and requires a host fee agreement with the municipality. The threshold is an investment of at least $200 million, or $50 million in an enterprise or opportunity zone ({a(OLR,"Office of Legislative Research analysis")}). One project has used it: a $386 million renovation of an existing data center in Windsor ({a(CTM,"CT Mirror, October 25, 2026")}).</p>
<p>Senate Majority Leader Bob Duff has said he will introduce a statewide moratorium in the next session. About half a dozen Connecticut municipalities have adopted a pause or a ban, the same report found. <a href="towns/state-ct.html">Connecticut, town by town <span aria-hidden="true">→</span></a></p>
<p>Nothing in state law addresses computing below the incentive threshold. That leaves the small end to local zoning.</p>

<h2 id="open">Open questions</h2>
<ol>
<li>What has the Economic Development working group recommended, and when will it report? The Record has found no public draft.</li>
<li>Does the exception cover computing that supports quantum research, such as classical servers beside a quantum machine, or only the quantum hardware itself? The enrolled text would answer this.</li>
<li>What can United Illuminating's New Haven substations serve today, by location? Only the utility can say.</li>
<li>Who in New Haven would use local computing if a small facility were allowed: hospitals, labs, startups, the city itself? No public survey exists.</li>
<li>If the permanent rule sets a size line, what number, and measured how: power, floor area, or both?</li>
</ol>

<h2 id="help">How to add to this file</h2>
<p>Corrections and documents are welcome, especially the enrolled ordinance, City Plan staff reports, and anything United Illuminating has said in public about load in the city. <a href="mailto:info@civiclanding.com?subject=New%20Haven%20file">Send a source</a>, or <a href="research-your-town.html?town=New%20Haven&amp;state=CT">research New Haven with an AI assistant</a> and send what it finds.</p>
<p style="margin-top:32px"><a class="text-link" href="towns/ct-new-haven.html">New Haven's entry in the Record <span aria-hidden="true">→</span></a> &nbsp; <a class="text-link" href="index.html#clock">The moratorium clock <span aria-hidden="true">→</span></a></p>
<p class="meta">Compiled December 3, 2026. The New Haven Independent report, the United Illuminating filing, the Yale pages and the CT Mirror reports were read directly. The enrolled ordinance, its number, and its effective date have not been confirmed against the city's legislative record.</p>'''
page('new-haven.html','New Haven: twelve months to write the rule','New Haven paused new data centers for a year and exempted quantum research. What the city decided, what its zoning says today, what is known about its power, and what is still open. Every fact sourced.',body)

# ---------- press page
P='https://civiclanding.com/record/'
body=f'''<p class="eyebrow"><a href="../#research">Research · The Regional Record</a> · For reporters</p>
<h1>For <em>reporters.</em></h1>
<p class="sub">The Regional Record is free to cite, quote, and link. This page lists what it holds, the findings that can be checked in an afternoon, and how to reach the person who compiled it.</p>
<div class="stats"><div class="stat"><b>252</b><span>municipalities with a page</span></div><div class="stat"><b>49</b><span>local measures adopted</span></div><div class="stat"><b>48</b><span>data center proposals</span></div><div class="stat"><b>2 of 81</b><span>closed sites with a public power record</span></div></div>
<h2 id="findings">Findings that hold up</h2>
<ol>
<li><b>Almost no closed factory has a public power record.</b> Of 81 closed or shrunken industrial sites in seven states, two have a documented electrical load on the public record, and both are in places that own their own utility. <a href="watts.html">Where are the watts?</a></li>
<li><b>Most local rules draw no line by size.</b> Of 49 local measures adopted, nine distinguish a small facility from a large one. <a href="data-workshop.html">The Power Line</a></li>
<li><b>Promises are documented; delivery mostly is not.</b> Of 35 built projects, seven have independent proof that the host community received what it was told. <a href="worked.html">What worked</a></li>
<li><b>The pauses have end dates.</b> The Record estimates when each temporary moratorium runs out. <a href="index.html#clock">The moratorium clock</a></li>
</ol>
<h2 id="method">How the Record is made</h2>
<p>Every entry cites a public source: a town document, a regulator's filing, or a news report. Figures are labeled by kind, so a developer's claim is never shown as a measurement. Entries read twice are marked. Corrections are published in the <a href="roundup.html">Weekly Roundup</a>. The Record names public officials and company officers, and does not name private residents.</p>
<p>Civic Landing takes no position on whether a town should say yes or no to a project.</p>
<h2 id="use">Using it</h2>
<ul>
<li><b>Town pages.</b> <a href="towns/index.html">One page per municipality</a>, with every sourced entry.</li>
<li><b>Data.</b> The tables are downloadable from each page as CSV.</li>
<li><b>Feed.</b> <a href="feed.xml">Subscribe to the Weekly Roundup</a> (RSS).</li>
<li><b>Credit.</b> &ldquo;The Regional Record, Civic Landing&rdquo; with a link to the page used.</li>
</ul>
<h2 id="contact">Contact</h2>
<p>Justin Higgins, founder, Civic Landing. <a href="mailto:info@civiclanding.com?subject=Press%20inquiry">info@civiclanding.com</a>. Questions about a specific entry get the source documents in reply.</p>
<p class="meta">Updated December 3, 2026.</p>'''
page('press.html','For reporters','What The Regional Record holds, four findings that can be checked, how it is made, and how to reach Civic Landing. Free to cite.',body)
