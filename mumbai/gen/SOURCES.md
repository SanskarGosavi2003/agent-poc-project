# Where the city's data may come from

The approved list. A fetcher may use nothing that is not on it. Checked live on 27 December 2026.

| Source | Gives | Licence | State |
|---|---|---|---|
| Overture Maps | outlines, places, land use, roads | ODbL, CDLA-Permissive, by theme | in use |
| OpenStreetMap, all tags (Overpass) | walls, gates, named societies, floors, colours, shops, stops, trees, roads | ODbL | fetched: `gather.py osm` |
| Open Buildings 2.5D (Google) | building heights | CC BY 4.0 | in use |
| Sentinel-2 | roof and ground colours, 10 m | Copernicus, free with credit | in use |
| Elevation tiles (AWS terrarium) | ground heights | open, by tile source | in use |
| Mapillary photos | wall colour where a wall is really seen | CC BY-SA 4.0 | positions fetched: `gather.py photos` |
| Mapillary map features | lights, poles, signs, banners, benches, bins | CC BY-SA 4.0 | `gather.py objects` |
| Panoramax | a few hundred street photos | per photo, mostly CC BY-SA 4.0 | fetched: `gather.py panoramax` |
| KartaView | street photos | CC BY-SA 4.0 | none at 27 points across the city (27 Dec 2026) |
| Flickr, open licences only (list: do-me/Flickr-Geo on Hugging Face) | older located photos of known places | per photo; only CC BY, CC BY-SA, CC0 and public domain may be used | sample of 8 of 5,150 files: about 114,000 located in the city, of which roughly 8,000 usable; to add |
| Mapillary 3D points | wall lines and heights measured from overlapping photos | CC BY-SA 4.0 | 55 of 60 sampled photos have them; thin, a few buildings per group; to add |
| Wikidata | names, years, heights, pictures | CC0 | fetched: `gather.py wikidata` |
| Wikimedia Commons | photos of known places | per file | limits fast callers: must go slowly |
| OpenAerialMap | one drone picture, Lokhandwala Lake, 5 cm | CC BY 4.0 | to add |
| Canopy height (Meta, WRI) | tree heights, 1 m | CC BY 4.0 | reachable, to add |
| ESA WorldCover | land cover, 10 m | CC BY 4.0 | reachable, to add |
| Copernicus DEM | ground and roofs, 30 m | free with credit | reachable, to add |
| AllThePlaces | chain shops and banks | CC0 | reachable, to add |
| Foursquare OS Places | shops and offices | Apache 2.0 | needs a login |
| Mumbai bus feed (community GTFS) | routes and stops | to be checked | not reached from here |
| BMC map server, OpenCity, DataMeet | plots, wards | to be checked | refused the connection from here |

Never: Google Maps and Street View, Apple Maps, Bing or Esri pictures. Their terms do not allow building models from them.

## Tried and not used

- **Wall colours from street photos** (`photo/colour.py`, 27 Dec 2026): the wall is found in the picture, but on 25 test buildings in Malad with a known colour it is off by 149 of 441, while one average colour for all is off by 39. The photos are mostly taken on foot: trees, pillars, lorries and dusk in front of the wall. It goes into no builder until `colour.py exam` beats the average.
- **Photo to 3D** (`photo/solve.py`): Mount Mary 2 of 30 photos placed, CSMT no photo handed out by Commons.
