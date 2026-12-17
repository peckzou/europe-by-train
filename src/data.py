import json
places={
'Heathrow':(51.47,-.4543),'South Bank':(51.504,-.114),'Big Ben':(51.5007,-.1246),'Borough Market':(51.5055,-.091),'Tower Bridge':(51.5055,-.0754),'Covent Garden':(51.5117,-.1226),'West End':(51.5114,-.128),'St Pancras':(51.5315,-.126),'Gare du Nord':(48.8809,2.3553),'Opéra':(48.8719,2.3316),'Eiffel Tower':(48.8584,2.2945),'Louvre':(48.8606,2.3376),'Tuileries Garden':(48.8635,2.3276),'Montmartre':(48.8865,2.3408),'Sacré-Cœur':(48.8867,2.3431),'Centraal':(52.3791,4.9),'Jordaan':(52.3745,4.883),'Canal cruise':(52.3758,4.884),'Rijksmuseum':(52.36,4.8852),'Vondelpark':(52.358,4.8736),'Zaanse Schans':(52.473,4.816),'Canal dinner':(52.375,4.881),'Canal breakfast':(52.3754,4.885),'Schiphol':(52.31,4.768)}
cities=['London','Paris','Amsterdam']
bases=['South Bank','Opéra','Jordaan']
week=['SAT','SUN','MON','TUE','WED','THU','FRI','SAT','SUN','MON']
# day / start / stop / time / travel / minutes / point / activities
raw=[
(1,'','Heathrow','11:30','Flight',0,'Heathrow arrivals','Meet after baggage claim. Heathrow is a suggested airport.'),
(1,'13:00','South Bank','14:00','Train + Tube',60,'Waterloo station clock','Check in or drop bags. Allow extra time for the airport transfer.'),
(1,'15:10','Big Ben','15:30','Walk',20,'Westminster Bridge, south end','Walk the riverfront for a view of Big Ben.'),
(2,'10:10','Borough Market','10:30','Jubilee + walk',20,'Borough Market, Three Crown Square','Take the Jubilee line to London Bridge. Share a market sandwich.'),
(2,'13:40','Tower Bridge','14:00','Walk',20,'Tower Bridge, south tower','Follow the south bank east past HMS Belfast.'),
(3,'10:35','Covent Garden','11:00','Walk',25,'Covent Garden Piazza','Cross Waterloo Bridge and catch the street performers.'),
(3,'19:00','West End','19:30','Walk',5,'West End theatre entrance','Allow 25 minutes to find seats. Confirm theatre and ticket time.'),
(4,'07:30','St Pancras','08:00','Tube + walk',30,'St Pancras International departures','Allow 90 minutes for international check-in. Verify ticket instructions.'),
(4,'09:30','Gare du Nord','12:50','Eurostar',140,'Gare du Nord arrivals','Set clocks one hour forward. Arrive in Paris local time.'),
(4,'13:30','Opéra','14:00','Metro + walk',30,'Palais Garnier steps','Drop bags near Opéra.'),
(4,'16:00','Eiffel Tower','16:30','Metro 8 + walk',30,'Champ de Mars','From Opéra take line 8 to École Militaire. Stroll to the Seine.'),
(5,'09:10','Louvre','09:30','Walk',20,'Louvre Pyramid','Allow for timed entry. Check opening hours.'),
(5,'14:15','Tuileries Garden','14:30','Walk',15,'Grand Bassin Rond','Walk west to the fountains. Toy boats are seasonal.'),
(6,'09:30','Montmartre','10:00','Metro 12 + walk',30,'Place du Tertre','Walk to a line 12 station, ride to Abbesses and explore the artists’ square.'),
(6,'13:55','Sacré-Cœur','14:00','Walk',5,'Sacré-Cœur steps','Follow Rue du Chevalier de la Barre to the basilica.'),
(7,'08:20','Gare du Nord','08:50','Metro + walk',30,'Gare du Nord Eurostar platforms','Check the departure board.'),
(7,'09:30','Centraal','12:50','Eurostar',200,'Amsterdam Centraal main hall','Ride through Belgium. Same time zone.'),
(7,'13:35','Jordaan','14:00','Tram + walk',25,'Westerkerk','Check in near the western canals.'),
(7,'16:15','Canal cruise','16:30','Walk',5,'Prinsengracht by Westerkerk','Allow ten minutes to board. Check the actual departure pier.'),
(8,'09:35','Rijksmuseum','10:00','Walk',25,'Museumplein entrance','Follow Prinsengracht south. Reserve a timed entry.'),
(8,'13:15','Vondelpark','13:30','Walk',15,'Vondelpark east entrance','Pick up picnic supplies and walk west.'),
(9,'08:55','Zaanse Schans','10:00','Train + walk',65,'Zaanse Schans windmills','Via Centraal and Zaandijk Zaanse Schans. Day trip only.'),
(9,'15:55','Jordaan','17:00','Walk + train',65,'Westerkerk','Return to the same Amsterdam base.'),
(9,'18:55','Canal dinner','19:00','Walk',5,'Jordaan canal terrace','Dinner by the water.'),
(10,'08:25','Canal breakfast','08:30','Walk',5,'Prinsengracht café','Have breakfast, then collect bags from the hotel.'),
(10,'10:30','Schiphol','11:20','Walk + train',50,'Schiphol departures','Walk to Centraal for an airport train. Verify terminal and baggage deadlines.'),
(10,'','Schiphol','15:00','Flight',0,'Schiphol departure gate','Departure time from the sample plan. Confirm your ticket.')]
days=[]
for d in range(1,11):
 c=(d-1)//3 if d<=9 else 2
 days.append(dict(day=d,city=cities[c],base=bases[c],week=week[d-1],night=bases[c] if d<10 else 'Depart',items=[]))
for d,start,name,end,mode,minutes,meet,note in raw:
 days[d-1]['items'].append(dict(start=start,name=name,end=end,mode=mode,minutes=minutes,meet=meet,note=note,xy=places[name]))
# day / display title / local time / travel / route
shots=[
(0,'Europe by train','','','Big Ben','Centraal'),
(1,'Arrive in London','11:30','Flight in    /    South Bank 14:00    /    Big Ben 15:30','South Bank','Big Ben'),
(2,'Borough Market','10:30','Leave 10:10    /    Jubilee + walk    /    20 min','South Bank','Borough Market'),
(2,'Tower Bridge','14:00','Market 13:40    /    Riverside walk    /    20 min','Borough Market','Tower Bridge'),
(3,'Covent Garden','11:00','Leave 10:35    /    Walk    /    25 min','South Bank','Covent Garden'),
(3,'West End show','19:30','Piazza 19:00    /    Walk 5 min    /    Doors 19:05','Covent Garden','West End'),
(4,'London → Paris','09:30 – 12:50','St Pancras to Gare du Nord    /    2h 20    /    +1 hour','St Pancras','Gare du Nord'),
(4,'Eiffel Tower & Seine','16:30','Opéra 16:00    /    Metro 8 + walk    /    30 min','Opéra','Eiffel Tower'),
(5,'The Louvre','09:30','Leave 09:10    /    Walk    /    20 min','Opéra','Louvre'),
(5,'Tuileries Garden','14:30','Louvre 14:15    /    Walk    /    15 min','Louvre','Tuileries Garden'),
(6,'Montmartre','10:00','Leave 09:30    /    Metro 12 + walk    /    30 min','Opéra','Montmartre'),
(6,'Sacré-Cœur','14:00','Place du Tertre 13:55    /    Walk    /    5 min','Montmartre','Sacré-Cœur'),
(7,'Paris → Amsterdam','09:30 – 12:50','Gare du Nord to Centraal    /    3h 20    /    via Belgium','Gare du Nord','Centraal'),
(7,'Canal cruise','16:30','Jordaan 16:15    /    Walk 5 min    /    Board 16:20','Jordaan','Canal cruise'),
(8,'Rijksmuseum','10:00','Leave 09:35    /    Walk    /    25 min','Jordaan','Rijksmuseum'),
(8,'Vondelpark picnic','13:30','Museum 13:15    /    Walk    /    15 min','Rijksmuseum','Vondelpark'),
(9,'Zaanse Schans','10:00','Leave 08:55    /    Train + walk    /    65 min','Jordaan','Zaanse Schans'),
(9,'Back to Amsterdam','17:00','Mills 15:55    /    Train + walk 65 min    /    Dinner 19:00','Zaanse Schans','Jordaan'),
(10,'Canal breakfast','08:30','Leave 08:25    /    Walk    /    5 min','Jordaan','Canal breakfast'),
(10,'Fly home','15:00','Leave 10:30    /    Walk + train 50 min    /    Schiphol 11:20','Jordaan','Schiphol')]
times=[0,5]+list(range(9,64,3))+[70]
for day in days:
 d=day['day'];day['time']=next(times[i] for i,s in enumerate(shots) if s[0]==d)
if __name__=='__main__':json.dump(days,open('out/itinerary.json','w'),ensure_ascii=False,indent=2)
