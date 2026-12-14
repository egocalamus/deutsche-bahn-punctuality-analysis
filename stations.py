"""The 105 big stations that appear in every month (Jul 2024 - Nov 2026), grouped by federal state."""

STATIONS_BY_STATE = {
 'Schleswig-Holstein': ['Bad Oldesloe','Kiel Hbf','Lübeck Hbf','Neumünster'],
 'Hamburg': ['Hamburg Dammtor','Hamburg Hbf','Hamburg-Altona','Hamburg-Harburg'],
 'Bremen': ['Bremen Hbf'],
 'Lower Saxony': ['Braunschweig Hbf','Göttingen','Hannover Hbf','Hildesheim Hbf','Lüneburg','Oldenburg (Oldb) Hbf','Osnabrück Hbf','Uelzen','Wolfsburg Hbf'],
 'Mecklenburg-Vorpommern': ['Rostock Hbf'],
 'Berlin': ['Berlin Friedrichstraße','Berlin Gesundbrunnen','Berlin Hauptbahnhof','Berlin Ostbahnhof','Berlin Potsdamer Platz','Berlin Südkreuz','Berlin Zoologischer Garten','Berlin-Lichtenberg','Berlin-Spandau','Berlin-Wannsee'],
 'Brandenburg': ['Cottbus Hbf','Flughafen BER','Frankfurt (Oder)','Potsdam Hbf'],
 'Saxony': ['Chemnitz Hbf','Dresden Hbf','Dresden-Neustadt','Leipzig Hbf'],
 'Saxony-Anhalt': ['Halle (Saale) Hbf','Magdeburg Hbf'],
 'Thuringia': ['Erfurt Hbf'],
 'North Rhine-Westphalia': ['Aachen Hbf','Bielefeld Hbf','Bochum Hbf','Bonn Hbf','Dortmund Hbf','Duisburg Hbf','Düsseldorf Hbf','Essen Hbf','Gelsenkirchen Hbf','Hagen Hbf','Hamm (Westf) Hbf','Herford','Köln Hbf','Köln Messe/Deutz','Mönchengladbach Hbf','Münster (Westf) Hbf','Neuss Hbf','Oberhausen Hbf','Paderborn Hbf','Rheine','Solingen Hbf','Wuppertal Hbf'],
 'Hesse': ['Darmstadt Hbf','Frankfurt (Main) Hbf','Frankfurt (Main) Süd','Fulda','Gießen','Hanau Hbf','Kassel Hbf','Kassel-Wilhelmshöhe','Wiesbaden Hbf'],
 'Rhineland-Palatinate': ['Kaiserslautern Hbf','Koblenz Hbf','Ludwigshafen (Rhein) Hbf','Mainz Hbf','Neustadt (Weinstr) Hbf','Trier Hbf','Worms Hbf'],
 'Saarland': ['Saarbrücken Hbf'],
 'Baden-Württemberg': ['Bietigheim-Bissingen','Bruchsal','Freiburg (Breisgau) Hbf','Heidelberg Hbf','Karlsruhe Hbf','Mannheim Hbf','Offenburg','Pforzheim Hbf','Plochingen','Singen (Hohentwiel)','Stuttgart Hbf','Tübingen Hbf','Ulm Hbf'],
 'Bavaria': ['Aschaffenburg Hbf','Augsburg Hbf','Bamberg','Fürth (Bay) Hbf','Ingolstadt Hbf','Landshut (Bay) Hbf','München Hbf','München Ost','München-Pasing','Nürnberg Hbf','Regensburg Hbf','Rosenheim','Würzburg Hbf'],
}


# Since November 2025 the data has every station, so I can also look inside Hamburg.
# Train stations in the city of Hamburg, grouped by the 7 districts (Bezirke).
HAMBURG_DISTRICTS = {
 'Hamburg-Mitte': ['Hamburg Hbf','Jungfernstieg','Stadthausbrücke','Landungsbrücken','Reeperbahn','Berliner Tor',
                   'Hammerbrook','Rothenburgsort','Tiefstack','Elbbrücken','Veddel','Wilhelmsburg'],
 'Altona':        ['Hamburg-Altona','Königstraße','Holstenstraße','Sternschanze','Diebsteich','Bahrenfeld','Ottensen',
                   'Othmarschen','Klein Flottbek','Hochkamp','Blankenese','Iserbrook','Sülldorf','Rissen'],
 'Eimsbüttel':    ['Hamburg Dammtor','Langenfelde','Stellingen','Eidelstedt','Elbgaustraße'],
 'Hamburg-Nord':  ['Landwehr','Friedrichsberg','Barmbek','Alte Wöhr (Stadtpark)','Rübenkamp','Ohlsdorf',
                   'Kornweg (Klein Borstel)','Hamburg Airport (Flughafen)'],
 'Wandsbek':      ['Hasselbrook','Wandsbeker Chaussee','Hoheneichen','Wellingsbüttel','Poppenbüttel',
                   'Hamburg-Tonndorf','Hamburg-Rahlstedt'],
 'Bergedorf':     ['Hamburg-Bergedorf','Nettelnburg','Allermöhe','Mittlerer Landweg','Billwerder-Moorfleet'],
 'Harburg':       ['Hamburg-Harburg','Harburg Rathaus','Heimfeld','Neuwiedenthal','Hamburg-Neugraben','Fischbek'],
}
