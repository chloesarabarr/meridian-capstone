# Sources

## Think first

Fill in each blank yourself, in plain words, before you look at the
request. Your agent leaves this section alone.

Section 2, the Census API. The request must name:

- the dataset and year: the American Community Survey (ACS) 5-year estimates, most recent year (2024 if that's the latest available)
- the fields: total population and median household income for each county
- the places: every county in California (state 06)
- who is asking: me, identified by my Census API key

Section 3, the USAFacts connector. You expect the request to name:

- the source: the U.S. Bureau of Labor Statistics (BLS), which produces the monthly unemployment rate (Local Area Unemployment Statistics for California, the Current Population Survey for the U.S.)
- the places: California and the United States
- the years: the last 24 months available, roughly late 2024 through late 2026

## Template

Leave this template as it is. Each source note is a copy of it, added
under "Source notes".

1. Which method did the pull use?
2. What is the source, its URL, the date, and the exact request that
   would repeat the pull?
3. Why did this method fit this data?
4. Did the rows pass through your agent on the way to the file?
5. What did you compare to check the data, and what were the two
   values?

## Source notes

### Census API: California counties (census_counties.csv)

1. Which method did the pull use?

   The Census Data API, called from a Python script
   (workshop-03/pulls/census_counties.py, run in .venv with the
   packages in workshop-03/requirements.txt). The script loads
   CENSUS_API_KEY from .env and writes the response straight to
   workshop-03/data/census_counties.csv.

2. What is the source, its URL, the date, and the exact request that
   would repeat the pull?

   - Source: U.S. Census Bureau, American Community Survey 5-year
     estimates, 2020-2024 (dataset year 2024). Fields: NAME,
     B01003_001E (total population), B19013_001E (median household
     income in the past 12 months, in 2024 inflation-adjusted dollars).
     58 rows, one per California county.
   - URL: https://api.census.gov/data/2024/acs/acs5
   - Date pulled: 2026-12-05
   - Exact request (replace KEY with your own Census API key):

     ```
     https://api.census.gov/data/2024/acs/acs5?get=NAME,B01003_001E,B19013_001E&for=county:*&in=state:06&key=KEY
     ```

     The script picks the newest ACS 5-year year itself, so rerunning
     it after a newer release would pull a later year. Use the address
     above to repeat this exact pull.

3. Why did this method fit this data?

   The Census Bureau publishes this data through an API, so a script
   could grab all 58 counties in one request, and anyone can rerun it
   to get the same pull.

4. Did the rows pass through your agent on the way to the file?

   Partly. The script wrote the rows straight to the file, but on the
   first run Claude Code's output showed a preview of the CSV, so some
   rows did reach the agent. On the second run I told it not to open
   the file, and it only printed the row count and the request address.

5. What did you compare to check the data, and what were the two
   values?

   I checked that the file has 58 rows, one for each California
   county. I also compared Los Angeles County's median household
   income: my file says 90,112 and Census QuickFacts (2020-2024) says
   $90,112. They match. This shows my script asked for the right year,
   field, and place, but since both numbers come from the Census, it
   can't show the Census itself is right.

### USAFacts connector: unemployment rate, California and U.S. (usafacts_unemployment.csv)

1. Which method did the pull use?

   The USAFacts connector (MCP server `usafacts`), from its Bureau of
   Labor Statistics source (`source_id: bls`). No script and no API
   key: the connector returned the rows into the chat, and the agent
   wrote them to workshop-03/data/usafacts_unemployment.csv.

2. What is the source, its URL, the date, and the exact request that
   would repeat the pull?

   - Source: publisher "U.S. Bureau of Labor Statistics", as the
     connector's citation gives it. Two monthly, seasonally adjusted
     series:
     - `LASST060000000000003`, "Unemployment Rate: California (S)",
       Local Area Unemployment Statistics (LA). 23 rows, December 2024
       to October 2026.
     - `LNS14000000`, "(Seas) Unemployment Rate", Labor Force
       Statistics from the Current Population Survey (LN). 24 rows,
       December 2024 to November 2026.
     - No value for October 2025 in either series. BLS footnote: "Data
       unavailable due to the 2025 lapse in appropriations." No
       California row for November 2026 was returned. October 2026 for
       California is marked "Preliminary."
   - URL (the citation's `public_url`):
     https://data.bls.gov/pdq/SurveyOutputServlet?series_id=LASST060000000000003&series_id=LNS14000000&years_option=specific_years&from_year=2024&to_year=2026
   - Date accessed: 2026-12-06, as the connector's citation gives it.
   - Exact request: the connector tool calls, in order. The pull was
     the last one; the file keeps December 2024 to November 2026 from
     its 2024-2026 response.

     ```
     get_source_tools
       {"source_id": "bls",
        "tools": ["searchSeries", "resolveSeries",
                  "listSeriesDimensions", "getSeriesData"]}

     call_source_tool
       {"source_id": "bls", "tool_name": "searchSeries",
        "arguments": {"query": "unemployment rate California seasonally adjusted",
                      "survey": "la", "limit": 25}}

     call_source_tool
       {"source_id": "bls", "tool_name": "getSeriesData",
        "arguments": {"seriesid": ["LASST060000000000003", "LNS14000000"],
                      "startyear": "2024", "endyear": "2026",
                      "catalog": true}}
     ```

     `LNS14000000` came from the "Key series IDs" table in the
     connector's BLS playbook (`get_source` with `source_id: bls`),
     not from a search.

3. Why did this method fit this data?

   I didn't know which agency published a monthly state unemployment
   rate, so the connector helped me find it. It listed BLS and FRED,
   and I picked BLS because it produces the number and FRED only
   republishes it. I didn't have to write a script or know the series
   IDs ahead of time.

4. Did the rows pass through your agent on the way to the file?

   Yes. The connector sent the data into the chat, and Claude Code
   copied the values into the CSV itself. That's different from the
   Census pull, where the script wrote the rows straight to the file.
   Because the agent typed the values, I checked the California column
   against the BLS page.

5. What did you compare to check the data, and what were the two
   values?

   I compared the California column in my file with the BLS public
   page from the citation. For example, December 2024: my file says
   5.4 and BLS says 5.4. They match. Older news reports say 5.5% for
   December 2024, but BLS has since revised it, so I compared against
   the current BLS page. October 2025 has no value for California or
   the U.S. because BLS didn't collect data during the 2025 federal
   government shutdown ("lapse in appropriations"), so I left it blank
   instead of filling it in.

### Firecrawl scrape: largest U.S. public companies (largest_companies.csv)

1. Which method did the pull use?

   Firecrawl's scrape tool (`firecrawl_scrape`) on the local `firecrawl`
   MCP server, not claude.ai Firecrawl. It used 1 credit. Firecrawl
   saved the result to a file. The agent copied it unchanged to
   workshop-03/data/largest_companies_scrape.json, and
   workshop-03/pulls/largest_companies.py turned the first table into
   workshop-03/data/largest_companies.csv (100 rows). No rows were
   retyped.

2. What is the source, its URL, the date, and the exact request that
   would repeat the pull?

   - Source: Wikipedia, "List of largest companies in the United States
     by revenue", first table, under the heading "List of the largest
     public / publicly traded companies". The page says the table is
     the 100 largest companies by revenue in 2025 (mostly for fiscal
     year 2024), according to the Fortune 500 list. Wikipedia is a copy
     of that list, not the original publisher.
     Columns: Rank, Name, Industry, Revenue (USD millions), Revenue
     growth, Employees, Headquarters.
   - URL: https://en.wikipedia.org/wiki/List_of_largest_companies_in_the_United_States_by_revenue
   - Date scraped: 2026-12-05. Firecrawl fetched the page live
     (`cacheState: miss`, HTTP 200, scrapeId
     01a248f6-704d-721f-8c3b-8132fbebf9f1).
   - Exact request:

     ```
     firecrawl_scrape
       {"url": "https://en.wikipedia.org/wiki/List_of_largest_companies_in_the_United_States_by_revenue",
        "formats": ["markdown"],
        "onlyMainContent": true}
     ```

     Then, with the result saved as
     workshop-03/data/largest_companies_scrape.json:

     ```
     .venv/bin/python workshop-03/pulls/largest_companies.py
     ```

     Wikipedia pages change. A later scrape can return different
     rows; the saved JSON is the copy this CSV came from.

3. Why did this method fit this data?

   The list only lives on a web page as a table, and I couldn't find
   an API or download that gives it as clean data. Wikipedia has an
   API, but it returns the page's markup, not a table. For one page,
   scraping with Firecrawl was the simplest choice, and it only used
   1 credit. The downside is that the scrape could break if the page
   layout changes.

4. Did the rows pass through your agent on the way to the file?

   Mostly no. Firecrawl saved the result to a file, and a script
   turned that file into the CSV, so Claude Code didn't retype the
   rows. It did look at the header and a few lines to check the
   format, so a small part of the data passed through it.

5. What did you compare to check the data, and what were the two
   values?

   I checked that the CSV has 100 rows and the same 7 columns as the
   Wikipedia table. Then I checked Apple's revenue against its 10-K
   on SEC EDGAR: my file says 391,035 (millions) and the 10-K says
   $391,035 million in total net sales for fiscal 2024. They match.
   The same 10-K shows $478,834 million for fiscal 2026, so the
   Wikipedia table is about two years old. Wikipedia also copies
   Fortune's list, so it isn't the original source.


  ## A source I checked

- Company and question: a WNBA team, like the LA Sparks, asking
  "Which players give us the most production for their salary?"
- Data I'd need: WNBA player stats by season (points, minutes,
  efficiency), plus each player's salary.
- Where it lives:
  - wehoop (part of the SportsDataverse project on GitHub) posts
    ready-made WNBA data files that anyone can download. It pulls its
    stats from ESPN and the WNBA's own stats site, so it passes the
    league's numbers along rather than producing them.
  - Spotrac (spotrac.com/wnba) lists player salaries on web pages.
- Which I'd use and why: wehoop for the stats, because the files are
  already prepared and downloadable, so I wouldn't need to scrape.
  For salaries I'd use Spotrac, but only as a stand-in. Salaries
  aren't published officially, so those numbers are reported
  estimates, and I'd have to match players by name between the two
  sources.

Key check (2026-12-05): workshop-03/pulls/check_key.py searched the 35 files Git would commit (tracked and untracked, not ignored) and all 6 commits in the history (all refs and reflog) for the exact CENSUS_API_KEY value from .env; it was not found anywhere.

## Which method first

To figure out which WNBA players give a team the most production for
their salary, I'd need each player's season stats and their salary.
For stats, I'd use wehoop, which posts ready-made WNBA data files on
GitHub. It pulls from ESPN and the WNBA's stats site, so it passes the
numbers along rather than producing them. Since the files are already
there, I'd download them first and write a source note instead of
using an API or a scrape. Salaries are harder because the league
doesn't publish them, so I'd use Spotrac as a stand-in and say the
numbers are reported estimates. To check the stats, I'd compare one
player's season against Basketball Reference, though both are copies
of league data. If I did this for a real team, their internal data,
like contracts and player health information, shouldn't pass through
my agent, so I'd run the scripts myself.