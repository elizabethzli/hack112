import csv
from cmu_graphics import *

def onAppStart(app):
    r,g,b = hex_to_rgb('71180f')
    app.background = rgb(r,g,b)
    app.startPic = 'start page.jpg'
    app.graphPic = 'graph.jpg'
    app.graph2Pic = 'graph2.jpg'
    app.instructionsPic = 'instructions.jpg'
    app.map = 'us Map.jpg'
    states = {'California': [(33, 135), (28, 162), (38, 200), (58, 223), (71, 224), (76, 205), (51, 165), (55, 143)],
              'Oregon': [(43, 103), (34, 133), (72, 144), (79, 115)],
              'Washington': [(55, 83), (54, 89), (44, 83), (42, 102), (47, 107), (80, 112), (85, 90)],
              'Nevada': [(57, 143), (51, 165), (76, 203), (90, 152)],
              'Montana': [(87, 92), (102, 132), (154, 131), (156, 101)],
              'Idaho': [(86, 88), (74, 144), (108, 151), (112, 132), (99, 127), (89, 92)],
              'Arizona': [(84, 191), (72, 224), (92, 241), (110, 243), (116, 195)],
              'Utah': [(92, 150), (85, 189), (119, 196), (122, 164), (109, 160), (108, 153)],
              'Wyoming': [(114, 128), (108, 159), (152, 165), (153, 134)],
              'Colorado': [(121, 163), (118, 194), (163, 198), (164, 168)],
              'New Mexico': [(118, 196), (112, 240), (154, 242), (156, 200)],
              'Texas': [(155, 206), (154, 242), (127, 241), (150, 269), (153, 261), (168, 268), (180, 289), (192, 295), (192, 282), (215, 264), (215, 231), (176, 222), (174, 206)],
              'Oklahoma': [(156, 199), (156, 205), (176, 205), (176, 222), (213, 230), (212, 204)],
              'Kansas': [(164, 175), (163, 199), (212, 202), (211, 176)],
              'Nebraska': [(154, 151), (153, 166), (164, 168), (165, 175), (211, 176), (202, 158)],
              'South Dakota': [(156, 126), (153, 150), (200, 156), (197, 128)],
              'North Dakota': [(158, 102), (156, 124), (198, 128), (194, 103)],
              'Minnesota': [(194, 106), (200, 146), (230, 150), (220, 138), (223, 119), (236, 111)],
              'Indiana': [(198, 145), (202, 170), (230, 174), (236, 160), (232, 152)],
              'Missouri': [(206, 173), (214, 182), (214, 205), (250, 207), (232, 174)],
              'Arkansas': [(213, 207), (218, 234), (238, 236), (242, 208)],
              'Louisiana': [(217, 236), (218, 261), (254, 268), (248, 256), (236, 252), (237, 238)],
              'Wisconsin': [(222, 121), (220, 137), (233, 152), (253, 155), (249, 129)],
              'Michigan': [(234, 122), (249, 131), (263, 124), (256, 141), (259, 158), (280, 161), (283, 147), (273, 123), (264, 115), (244, 113)],
              'Illinois': [(252, 155), (233, 155), (234, 182), (248, 203), (256, 193)],
              'Indiana': [(254, 162), (270, 160), (274, 180), (255, 190)],
              'Mississippi': [(240, 218), (235, 250), (254, 254), (257, 218)],
              'Alabama': [(258, 218), (258, 252), (280, 249), (274, 219)],
              'Tennessee': [(248, 207), (245, 217), (281, 215), (299, 201)],
              'Kentucky': [(249, 202), (274, 181), (289, 184), (295, 195), (285, 201)],
              'Ohio': [(272, 161), (286, 161), (296, 154), (300, 170), (290, 182), (274, 180)],
              'West Virginia': [(302, 170), (291, 185), (294, 192), (302, 194), (318, 171)],
              'Virginia': [(287, 203), (292, 194), (300, 194), (316, 171), (338, 194)],
              'North Carolina': [(300, 198), (282, 214), (315, 212), (323, 219), (335, 194)],
              'South Carolina': [(288, 216), (293, 212), (314, 213), (323, 218), (307, 234)],
              'Georgia': [(275, 218), (289, 216), (309, 235), (301, 252), (286, 252)],
              'Florida': [(264, 250), (308, 248), (324, 276), (316, 290), (296, 260), (265, 254)],
              'Maryland': [(308, 171), (330, 168), (333, 178), (338, 177), (333, 186), (325, 174), (309, 173)],
              'Delaware': [(329, 167), (333, 166), (338, 176), (332, 178)],
              'Pennsylvania': [(298, 152), (301, 171), (335, 165), (330, 149)],
              'New York': [(302, 151), (304, 141), (319, 138), (322, 127), (334, 124), (340, 155), (332, 149)],
              'Vermont': [(336, 122), (338, 137), (344, 138), (344, 119)],
              'New Jersey': [(334, 154), (335, 162), (332, 166), (337, 170), (341, 164), (340, 155)],
              'Connecticut': [(340, 146), (340, 155), (350, 150), (348, 144)],
              'Rhode Island': [(354, 146), (350, 144), (350, 148), (352, 148)],
              'Massachusetts': [(339, 140), (340, 147), (350, 142), (362, 144), (354, 137)],
              'New Hampshire': [(344, 119), (345, 138), (354, 138), (347, 118)],
              'Maine': [(354, 132), (348, 118), (351, 96), (360, 96), (372, 116)],
              'Alaska': [(89, 256), (68, 248), (48, 258), (42, 269), (38, 287), (44, 316), (64, 305), (83, 300), (96, 303), (120, 318), (120, 313), (92, 297)],
              'Hawaii': [(102, 272), (139, 288), (150, 308), (160, 302), (146, 286), (106, 268)],
              'Iowa': [(199, 149), (209, 172), (232, 174), (230, 151)]}
    app.states = dict()
    for state in states:
        points = states[state]
        app.states[state] = []
        for x, y in points:
            x = x/400*app.width
            y = y/400*app.height
            app.states[state].append((x,y))
    app.selectedState = None
    app.currX = app.width/3 + app.width/2
    app.selectedYear = '2019'
    app.statesVisible = False
    app.x = None
    app.y = None
    app.ombre = [(238, 138, 129), (226, 55, 40), (90, 19, 12)]
    

def hex_to_rgb(hex):
  return tuple(int(hex[i:i+2], 16) for i in (0, 2, 4))

def start_redrawAll(app):
    imageWidth, imageHeight = getImageSize(app.startPic)
    imageHeight = app.width/imageWidth * imageHeight
    drawImage(app.startPic, app.width//2, app.height//2, align='center',width=app.width,height=imageHeight)
    

def start_onMousePress(app, mouseX, mouseY):
    if 90*app.width/400 <= mouseX <= 186*app.width/400 and 281*app.height/400 <= mouseY <= 329*app.height/400:
        setActiveScreen('instructions')
    elif 210*app.width/400 <= mouseX <= 306*app.width/400 and 281*app.height/400 <= mouseY <= 332*app.height/400:
        setActiveScreen('graphs')
        app.background = None

def drawInfoBox(app):
    if app.selectedState == None:
        return
    labels = []
    raceIndex = 1
    yearIndex = 2
    rateIndex = 3
    with open('maternalmortusashare.csv', newline='') as csvfile:
        data = csv.reader(csvfile, delimiter=',', quotechar='|')
        for line in data:
            if app.selectedState in line and app.selectedYear in line:
                    labels.append((line[raceIndex], line[yearIndex], str(pythonRound(float(line[rateIndex]), 2))))
        
    x, y = app.x, app.y
    width = app.width/4
    height = app.height/3
    if x-width/2 < 0:
        x = width/2
    elif x+width/2 > app.width:
        x = app.width - width/2
    if y-height/2 < 0:
        y = height/2
    elif y+height/2 > app.height:
        y = app.height - height/2
    fontSize = width/8
    titleY = y-height/2+width/5
    blackRate = labels[0][2]
    whiteRate = labels[1][2]
    factor = pythonRound(float(blackRate)/float(whiteRate),2)
    if factor > 3:
        r, g, b = app.ombre[2]
    elif factor > 1.5:
        r, g, b = app.ombre[1]
    else:
        r, g, b = app.ombre[0]
    drawRect(x, y, width, height, fill=rgb(r,g,b), align='center')
    for i in range(len(labels)):
        race = labels[i][0]
        rate = labels[i][2]
        drawLabel(race + ': ' + rate, x, titleY + (i+1.5)*fontSize, size=fontSize*.7, font='lato', fill='lemonChiffon')
    drawLabel(app.selectedState, x, titleY, size=fontSize, fill='lemonChiffon')
    drawLabel(f"Black women's MMR", x, titleY + 4*fontSize, size=fontSize*.7, font='lato', fill='lemonChiffon')
    drawLabel(f"is {factor}x higher than", x, titleY + 5*fontSize, size=fontSize*.7, font='lato', fill='lemonChiffon')
    drawLabel(f"White women's MMR", x, titleY + 6*fontSize, size=fontSize*.7, font='lato', fill='lemonChiffon')

def drawButton(app):
    drawCircle(370*app.width/400, 360*app.height/400, app.width/35, border='black', fill=None)
    if app.statesVisible:
        drawCircle(370*app.width/400, 360*app.height/400, app.width/38, fill='gray')

def map_redrawAll(app):
    imageWidth, imageHeight = getImageSize(app.map)
    imageHeight = app.width/imageWidth * imageHeight
    drawImage(app.map, app.width//2, app.height//2, align='center',width=app.width,height=imageHeight)
    size = app.height/24
    drawLabel('Maternal Mortality Rates By State and Race', app.width/2, 2*size, size=size, font='lato', bold=True)
    drawLabel('(per 1000 births)', app.width/2, 3*size, size=size/2, font='lato')
    if app.statesVisible:
        drawStates(app)
    drawButton(app)
    drawYearSlider(app)
    drawBackButton(app)
    drawColorKey(app)
    drawInfoBox(app)

def drawBackButton(app):
    buttonWidth = app.width/10
    buttonHeight = app.height/20
    left = app.width/10
    top = app.height - app.height/8
    drawRect(left, top, buttonWidth, buttonHeight, fill=None, border='black', borderWidth=2)
    drawLabel('back', left+buttonWidth/2, top+buttonHeight/2, font='lato')

'''def drawKey(app):
    width = app.width/2
    height = app.height/5
    fontSize = height/6
    drawRect(app.width-width, app.height-height, width, height, fill='white', border='black')
    drawLabel('AI/AN:', app.width-width/2, app.height-2*height/3-fontSize/2,  size=fontSize, font='lato')
    drawLabel('American Indian and Alaskan Native', app.width-width/2, app.height-2*height/3+fontSize/2,size=fontSize*0.7, font='lato')
    drawLabel('A/NH/PI:', app.width-width/2, app.height-height/3-fontSize/2,  size=fontSize, font='lato')
    drawLabel('Asian, Native Hawaiian, Pacific Islander', app.width-width/2, app.height-height/3+fontSize/2,  size=fontSize*0.7, font='lato')
    '''
def drawStates(app): 
    for state in app.states:
        raceIndex = 1
        yearIndex = 2
        rateIndex = 3
        labels = []
        with open('maternalmortusashare.csv', newline='') as csvfile:
            data = csv.reader(csvfile, delimiter=',', quotechar='|')
            for line in data:
                if state in line and app.selectedYear in line:
                        labels.append((line[raceIndex], line[yearIndex], str(pythonRound(float(line[rateIndex]), 2))))
        blackRate = labels[0][2]
        whiteRate = labels[1][2]
        factor = pythonRound(float(blackRate)/float(whiteRate),2)
        if factor > 3:
            r, g, b = app.ombre[2]
        elif factor > 1.5:
            r, g, b = app.ombre[1]
        else:
            r, g, b = app.ombre[0]
        points = app.states[state]
        newPoints = []
        for x, y in points:
            newPoints.append(x)
            newPoints.append(y)
        drawPolygon(*newPoints, fill=rgb(r,g,b), opacity=50)

def drawColorKey(app):
    startHeight = app.height*.52
    height = app.height/3
    colors = [(238, 138, 129), (226, 55, 40), (90, 19, 12)]
    rgbColors = [rgb(r, g, b) for (r, g, b) in colors]
    drawRect(370*app.width/400, startHeight, app.width/35, height, fill=gradient(rgbColors[0], rgbColors[1], rgbColors[2], start='top'))
    for i in range(3):   
        labels = ['0-1.5x', '1.5-3x', '>3x']
        drawLabel(labels[i], 370*app.width/400, startHeight + height/2.1*i, font='lato', size=app.width/40, align='right')
        
    
def drawYearSlider(app):
    leftX = app.width/3
    topY = app.height*7/8
    length = app.width/2
    height = app.height/30
    drawRect(leftX, topY, length, height, fill='gray')
    drawRect(app.currX, topY+height/2, length/21, height*2, align='center')
    drawLabel(app.selectedYear, app.width/3+length/2, topY*.98, size=app.height/30)
    drawLabel('1999', leftX, topY+height*1.4, size=app.height/40)
    drawLabel('2019', leftX+length, topY+height*1.4, size=app.height/40)

def map_onMousePress(app, mouseX, mouseY):
    app.selectedState = getState(app, mouseX, mouseY)
    if app.selectedState != None:
        app.x, app.y = mouseX, mouseY
    else:
        app.x, app.y = None, None
    if distance(mouseX, mouseY, 370*app.width/400, 360*app.height/400) <= app.width/38:
        app.statesVisible = not app.statesVisible
    buttonWidth = app.width/10
    buttonHeight = app.height/20
    buttonLeft = app.width/10
    buttonTop = app.height - app.height/8
    if buttonLeft <= mouseX <= buttonLeft + buttonWidth and buttonTop <= mouseY <= buttonTop + buttonHeight:
        setActiveScreen('start')
        app.selectedYear = '2019'
        r,g,b = hex_to_rgb('71180f')
        app.background = rgb(r,g,b)
        app.currX = app.width/3 + app.width/2
    leftX = app.width/3
    topY = app.height*7/8
    length = app.width/2
    height = app.height/30
    if topY-height < mouseY < topY+height*2 and leftX < mouseX < leftX + length:
        app.currX = mouseX
    app.selectedYear = str(int((app.currX - app.width/3)/(app.width/2)*20) + 1999)

def is_point_in_polygon(polygon, px, py):
    n = len(polygon)
    inside = False
    x1, y1 = polygon[0]
    for i in range(n + 1):
        x2, y2 = polygon[i % n]
        if min(y1, y2) < py <= max(y1, y2) and px <= max(x1, x2):
            if y1 != y2:
                x_intersect = (py - y1) * (x2 - x1) / (y2 - y1) + x1
            if x1 == x2 or px <= x_intersect:
                inside = not inside
        x1, y1 = x2, y2
    return inside

def getState(app, mouseX, mouseY):
    bestState = None
    bestDistance = None
    for state in app.states:
        points = app.states[state]
        inState = is_point_in_polygon(points, mouseX, mouseY)
        if inState:
            return state

def graphs_redrawAll(app):
    graph1Width, graph1Height = getImageSize(app.graphPic)
    graph1Height = app.width*.7/graph1Width * graph1Height
    graph2Width, graph2Height = getImageSize(app.graph2Pic)
    graph2Height = app.width/2/graph2Width * graph2Height
    totHeight = graph1Height + graph2Height
    drawImage(app.graphPic, app.width/2, app.height/4, align='center',width=app.width*.7,height=graph1Height)
    drawImage(app.graph2Pic, app.width/2, app.height*3/5, align='center',width=app.width/2,height=graph2Height)
    drawBackButton(app)

def graphs_onMousePress(app, mouseX, mouseY):
    buttonWidth = app.width/10
    buttonHeight = app.height/20
    buttonLeft = app.width/10
    buttonTop = app.height - app.height/8
    if buttonLeft <= mouseX <= buttonLeft + buttonWidth and buttonTop <= mouseY <= buttonTop + buttonHeight:
        setActiveScreen('start')
        app.selectedYear = '2019'
        r,g,b = hex_to_rgb('71180f')
        app.background = rgb(r,g,b)
        app.currX = app.width/3 + app.width/2

def instructions_redrawAll(app):
    imageWidth, imageHeight = getImageSize(app.instructionsPic)
    imageHeight = app.width/imageWidth * imageHeight
    drawImage(app.instructionsPic, app.width/2, app.height/2, align='center',width=app.width,height=imageHeight)

def instructions_onMousePress(app, mouseX, mouseY):
        setActiveScreen('map')
        app.background = None

def distance(x0, y0, x1, y1):
    return (abs(x0-x1)**2 + abs(y0-y1)**2)**0.5

def main():
    runAppWithScreens(initialScreen='start', width=700, height=700)

main()

