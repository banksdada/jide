# Data for the UK city pages: "Gospel singer and worship leader in <city>".
#
# RULES (read before editing):
# - Only facts that can be checked go here. Jide is London-based. Nothing on these pages says he has
#   performed in a city unless the "performed" field is filled in, and it is only filled in after Jide
#   confirms it (what he did, roughly when, and that he is happy for it to be published).
# - "rail" is the fastest direct train time from London, rounded, from operator and Trainline timetables
#   checked on 30 Nov 2026. Timetables change, so the pages say "check before you plan".
# - Distances are straight-line miles from central London, worked out by the build script from lat/lon.
# - "nearby" lists places within easy reach of the city centre. It only invites enquiries from those areas.
# - Belfast is not included: there is no train from London and no travel time was verified.
#
# To record a real event, set  performed="Jide led worship at ... in 2019."  and rebuild.

# band: how the page talks about planning the journey.
#   short  = fastest train about 1h35 or less (many events can be a single-day trip)
#   medium = about 1h45 to 2h15 (half a day each way)
#   long   = 2h40 or more (plan early; overnight stay likely)
CITIES = [
 # ----------------------------------------------------------------- North of England
 dict(slug="manchester", name="Manchester", region="North West England", group="north", band="medium",
      lat=53.4808, lon=-2.2426, rail="about 2 hours",
      fact="Manchester is the main city of Greater Manchester, in the North West of England.",
      nearby=["Salford", "Stockport", "Bolton"], performed=""),
 dict(slug="leeds", name="Leeds", region="West Yorkshire", group="north", band="medium",
      lat=53.8008, lon=-1.5491, rail="about 2 hours",
      fact="Leeds is the largest city in West Yorkshire.",
      nearby=["Bradford", "Wakefield", "Harrogate"], performed=""),
 dict(slug="liverpool", name="Liverpool", region="Merseyside", group="north", band="medium",
      lat=53.4084, lon=-2.9916, rail="a little over 2 hours",
      fact="Liverpool is a port city on the River Mersey.",
      nearby=["Birkenhead", "St Helens", "Southport"], performed=""),
 dict(slug="sheffield", name="Sheffield", region="South Yorkshire", group="north", band="medium",
      lat=53.3811, lon=-1.4701, rail="about 2 hours",
      fact="Sheffield is in South Yorkshire, on the edge of the Peak District.",
      nearby=["Rotherham", "Barnsley", "Chesterfield"], performed=""),
 dict(slug="york", name="York", region="North Yorkshire", group="north", band="medium",
      lat=53.9591, lon=-1.0815, rail="about 1 hour 45 minutes",
      fact="York is a walled city in North Yorkshire, known for its Minster.",
      nearby=["Selby", "Harrogate", "Malton"], performed=""),
 dict(slug="newcastle", name="Newcastle", region="North East England", group="north", band="long",
      lat=54.9783, lon=-1.6178, rail="about 2 hours 45 minutes",
      fact="Newcastle upon Tyne is the main city of the North East of England, on the River Tyne.",
      nearby=["Gateshead", "Sunderland", "Durham"], performed=""),
 # ----------------------------------------------------------------- Midlands
 dict(slug="birmingham", name="Birmingham", region="West Midlands", group="midlands", band="short",
      lat=52.4862, lon=-1.8904, rail="about 1 hour 20 minutes",
      fact="Birmingham is the second-largest city in the UK by population.",
      nearby=["Solihull", "Wolverhampton", "Walsall"], performed=""),
 dict(slug="nottingham", name="Nottingham", region="East Midlands", group="midlands", band="short",
      lat=52.9548, lon=-1.1581, rail="about 1 hour 30 minutes",
      fact="Nottingham is a city in the East Midlands, on the River Trent.",
      nearby=["Derby", "Beeston", "Mansfield"], performed=""),
 dict(slug="leicester", name="Leicester", region="East Midlands", group="midlands", band="short",
      lat=52.6369, lon=-1.1398, rail="about 1 hour",
      fact="Leicester is a city in the East Midlands.",
      nearby=["Loughborough", "Hinckley", "Market Harborough"], performed=""),
 dict(slug="coventry", name="Coventry", region="West Midlands", group="midlands", band="short",
      lat=52.4068, lon=-1.5197, rail="under an hour",
      fact="Coventry is a city in the West Midlands.",
      nearby=["Rugby", "Nuneaton", "Leamington Spa"], performed=""),
 # ----------------------------------------------------------------- South and East
 dict(slug="bristol", name="Bristol", region="South West England", group="south", band="medium",
      lat=51.4545, lon=-2.5879, rail="about 1 hour 45 minutes",
      fact="Bristol is a port city in the South West of England.",
      nearby=["Bath", "Weston-super-Mare", "Clevedon"], performed=""),
 dict(slug="southampton", name="Southampton", region="Hampshire", group="south", band="short",
      lat=50.9097, lon=-1.4044, rail="about 1 hour 10 minutes",
      fact="Southampton is a port city on the south coast of England.",
      nearby=["Eastleigh", "Winchester", "Fareham"], performed=""),
 dict(slug="portsmouth", name="Portsmouth", region="Hampshire", group="south", band="short",
      lat=50.8198, lon=-1.0880, rail="about 1 hour 25 minutes",
      fact="Portsmouth is a coastal city in Hampshire, on Portsea Island.",
      nearby=["Gosport", "Havant", "Fareham"], performed=""),
 dict(slug="brighton", name="Brighton", region="East Sussex", group="south", band="short",
      lat=50.8225, lon=-0.1372, rail="about 1 hour",
      fact="Brighton is a seaside city on the south coast, joined with Hove.",
      nearby=["Hove", "Worthing", "Lewes"], performed=""),
 dict(slug="norwich", name="Norwich", region="Norfolk", group="south", band="short",
      lat=52.6309, lon=1.2974, rail="about 1 hour 35 minutes",
      fact="Norwich is a city in Norfolk, in the East of England.",
      nearby=["Wymondham", "Dereham", "Great Yarmouth"], performed=""),
 dict(slug="plymouth", name="Plymouth", region="Devon", group="south", band="long",
      lat=50.3755, lon=-4.1427, rail="about 3 hours 10 minutes",
      fact="Plymouth is a coastal city in Devon, in the South West of England.",
      nearby=["Torpoint", "Saltash", "Tavistock"], performed=""),
 # ----------------------------------------------------------------- Wales
 dict(slug="cardiff", name="Cardiff", region="Wales", group="wales", band="medium",
      lat=51.4816, lon=-3.1791, rail="about 1 hour 50 minutes",
      fact="Cardiff is the capital of Wales.",
      nearby=["Newport", "Penarth", "Barry"], performed=""),
 dict(slug="swansea", name="Swansea", region="Wales", group="wales", band="long",
      lat=51.6214, lon=-3.9436, rail="about 2 hours 45 minutes",
      fact="Swansea is a city on Swansea Bay, in South Wales.",
      nearby=["Neath", "Port Talbot", "Llanelli"], performed=""),
 # ----------------------------------------------------------------- Scotland
 dict(slug="edinburgh", name="Edinburgh", region="Scotland", group="scotland", band="long",
      lat=55.9533, lon=-3.1883, rail="just over 4 hours",
      fact="Edinburgh is the capital of Scotland.",
      nearby=["Leith", "Musselburgh", "Livingston"], performed=""),
 dict(slug="glasgow", name="Glasgow", region="Scotland", group="scotland", band="long",
      lat=55.8642, lon=-4.2518, rail="between 4 and 5 hours",
      fact="Glasgow is the largest city in Scotland.",
      nearby=["Paisley", "Clydebank", "Motherwell"], performed=""),
]

# Hub sections, in display order: (group key, heading, short blurb)
CITY_GROUPS = [
 ("north", "North of England", "Manchester, Leeds, Liverpool and the cities around them."),
 ("midlands", "Midlands", "Cities within about an hour and a half of London by train."),
 ("south", "South, South West and East of England", "Coastal and regional cities from Brighton to Plymouth and Norwich."),
 ("wales", "Wales", "Cardiff and Swansea."),
 ("scotland", "Scotland", "Edinburgh and Glasgow, the longest journeys on this list."),
]

LONDON_ORIGIN = (51.5074, -0.1278)  # central London, for the straight-line distance

# Main rail route: (London terminal, station in the city). Well-known, stable facts.
STATIONS = {
 "manchester": ("London Euston", "Manchester Piccadilly"),
 "leeds": ("London King's Cross", "Leeds station"),
 "liverpool": ("London Euston", "Liverpool Lime Street"),
 "sheffield": ("London St Pancras International", "Sheffield station"),
 "york": ("London King's Cross", "York station"),
 "newcastle": ("London King's Cross", "Newcastle Central"),
 "birmingham": ("London Euston", "Birmingham New Street"),
 "nottingham": ("London St Pancras International", "Nottingham station"),
 "leicester": ("London St Pancras International", "Leicester station"),
 "coventry": ("London Euston", "Coventry station"),
 "bristol": ("London Paddington", "Bristol Temple Meads"),
 "southampton": ("London Waterloo", "Southampton Central"),
 "portsmouth": ("London Waterloo", "Portsmouth and Southsea"),
 "brighton": ("London Victoria", "Brighton station"),
 "norwich": ("London Liverpool Street", "Norwich station"),
 "plymouth": ("London Paddington", "Plymouth station"),
 "cardiff": ("London Paddington", "Cardiff Central"),
 "swansea": ("London Paddington", "Swansea station"),
 "edinburgh": ("London King's Cross", "Edinburgh Waverley"),
 "glasgow": ("London Euston", "Glasgow Central"),
}

# Verified Jide facts, all already published on the existing 20 microsites (client-confirmed).
# One is rotated onto each city page so pages differ by real content, not by swapped names.
BIO_FACTS = [
 "He began playing guitar for church and student music groups in Nigeria in the 1980s, and led music for the New Covenant Churches across the country until 1998.",
 "In 2005 he was guest UK music minister at the Nigeria Turning Point Prayer Rally in Abuja Stadium, and he has been a guest music minister at concerts and churches in The Gambia, Sierra Leone, Hungary, Germany, Toronto and Maryland.",
 "With the New Covenant music team he organised major concerts at Trenchard Hall, University of Ibadan, including Rejoice '97 and He is Risen '98, which became favourites on television.",
 "He taught himself music, and his five albums, Treasures, So So Wonder, Love Connection, Roots and Dreams, move between ballads, pop, reggae and contemporary afro-rhythms.",
 "He sings and plays piano, has played guitar and bass in bands since his student days, and has trained choirs and directed music teams, so he is used to leading alongside others.",
]

# Third FAQ, rotated. (question, answer) all taken from the existing microsites.
ROTATING_FAQS = [
 ("Can I hear Jide's music before I book?", "Yes. The Music page lists all five albums, and the Watch page has his videos."),
 ("Does Jide only sing gospel?", "No. Gospel and worship are central, but his songwriting also covers ballad, pop, reggae, R&B and contemporary afro-rhythms."),
 ("Can Jide lead with our own musicians?", "Tell him about your team in the enquiry. He has led and trained music teams for many years."),
]
