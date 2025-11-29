import pandas as pd
import matplotlib.pyplot as plt
import networkx as nx
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.cm import ScalarMappable
from matplotlib.colors import Normalize

InjuriesPerPosition = [[0 for _ in range(5)] for _ in range(9)]
InjuriesPerPitch = [[0 for _ in range(5)] for _ in range(2)]

class Days_Per_Injury:
    def __init__(self,string,Natural1,Natural7,Natural28,Natural42,Syntetic1,Syntetic7,Syntetic28,Syntetic42):
        self.BodyPart = string
        self.Natural1 = Natural1
        self.Natural7 = Natural7
        self.Natural28 = Natural28
        self.Natural42= Natural42
        self.Syntetic1 = Syntetic1
        self.Syntetic7 = Syntetic7
        self.Syntetic28 =Syntetic28
        self.Syntetic42 = Syntetic42


knee = Days_Per_Injury("Knee", 0, 0, 0, 0, 0, 0, 0, 0)
ankle = Days_Per_Injury("Ankle", 0, 0, 0, 0, 0, 0, 0, 0)
toes = Days_Per_Injury("Toes", 0, 0, 0, 0, 0, 0, 0, 0)
foot = Days_Per_Injury("Foot", 0, 0, 0, 0, 0, 0, 0, 0)
heel = Days_Per_Injury("Heel", 0, 0, 0, 0, 0, 0, 0, 0)
class Injury:
    def __init__(self, BodyPart, Pitch, DaysInjured,Game,Play,StadiumType,Temperature,Weather,PlayType,speed):
        self.BodyPart = BodyPart
        self.Pitch = Pitch
        self.DaysInjured = DaysInjured
        self.Game = Game
        self.Play = Play
        self.StadiumType = StadiumType
        self.Temperature = Temperature
        self.Weather =Weather
        self.PlayType = PlayType
        self.speed = speed

class Player:
    def __init__(self, id, InjuryRecord,roster):
        self.id = id
        self.InjuryRecord = InjuryRecord
        self.roster = roster

    def Print(self):
        print("\n\nNEW PLAYER !!! ----------------\n")
        print("I have id " + str(self.id) + " and total Injuries: ")
        for injury in self.InjuryRecord:
            print("Injury at " + str(injury.BodyPart) +" which lasted " + str(injury.DaysInjured) + " and Happened at"+ str(injury.Game))

def check_dm_columns(row):
    if row['DM_M1'] == 1 and row['DM_M7'] == 1 and row['DM_M28'] == 0 and row['DM_M42'] == 0:
        return 1
    elif row['DM_M7'] == 1 and row['DM_M1'] == 1 and row['DM_M28'] == 0 and row['DM_M42'] == 0:
        return 2
    elif row['DM_M28'] == 1 and row['DM_M1'] == 1 and row['DM_M7'] == 1 and row['DM_M42'] == 0:
        return 3
    elif row['DM_M42'] == 1 and row['DM_M1'] == 1 and row['DM_M7'] == 1 and row['DM_M28'] == 1:
        return 4
    else:
        return 0 

def toDays(num):
    if num ==1:
        return 6
    elif num ==2 :
        return 27
    elif num ==3 :
        return 41
    else:
        return 60


def InjuryAndIndex(index,Bodypart):
    if Bodypart =="Knee":
        InjuriesPerPosition[index][0] +=1
    elif Bodypart == "Ankle":
        InjuriesPerPosition[index][1] +=1
    elif Bodypart == "Toes":
        InjuriesPerPosition[index][2] +=1
    elif Bodypart =="Foot":
        InjuriesPerPosition[index][3]+=1
    elif Bodypart =="Heel":
        InjuriesPerPosition[index][4]+=1
        

def addInjuryToPosition(BodyPart,Position):
    if Position =="Quarterback" :
        InjuryAndIndex(0,BodyPart)
    elif Position =="Wide Receiver" :
        InjuryAndIndex(1,BodyPart)
    elif Position == "Linebacker":
        InjuryAndIndex(2,BodyPart)
    elif Position == "Running Back":
        InjuryAndIndex(3,BodyPart)
    elif Position== "Defensive Lineman":
            InjuryAndIndex(4,BodyPart)
    elif Position == "Cornerback":
        InjuryAndIndex(5,BodyPart)
    elif Position =="Offensive Lineman":
        InjuryAndIndex(6,BodyPart)
    elif Position =="Kicker":
        InjuryAndIndex(7,BodyPart)
    else :
        InjuryAndIndex(8,BodyPart)
    
def printInjuriesSummary():
    positions = [
        "Quarterback", "Wide Receiver", "Linebacker", "Running Back",
        "Defensive Lineman", "Cornerback", "Offensive Lineman", "Kicker", "Other"
    ]
    body_parts = ["Knee", "Ankle", "Toes", "Foot", "Heel"]

    print("\nInjuries Summary by Position and Body Part:")
    print("--------------------------------------------------")
    print(f"{'Position':<20}{'Knee':<10}{'Ankle':<10}{'Toes':<10}{'Foot':<10}{'Heel':<10}")
    print("--------------------------------------------------")
    for i, position in enumerate(positions):
        print(
            f"{position:<20}"
            f"{InjuriesPerPosition[i][0]:<10}"
            f"{InjuriesPerPosition[i][1]:<10}"
            f"{InjuriesPerPosition[i][2]:<10}"
            f"{InjuriesPerPosition[i][3]:<10}"
            f"{InjuriesPerPosition[i][4]:<10}"
        )
    print("--------------------------------------------------")

def GetInjuryPerPitch(pitch,Injury):
    if(pitch =="natural"):
        if Injury =="Knee":
            InjuriesPerPitch[0][0] +=1
        elif Injury == "Ankle":
            InjuriesPerPitch[0][1] +=1
        elif Injury == "Toes":
            InjuriesPerPitch[0][2] +=1
        elif Injury =="Foot":
            InjuriesPerPitch[0][3]+=1
        elif Injury =="Heel":
            InjuriesPerPitch[0][4]+=1
    else :
        if Injury =="Knee":
            InjuriesPerPitch[1][0] +=1
        elif Injury == "Ankle":
            InjuriesPerPitch[1][1] +=1
        elif Injury == "Toes":
            InjuriesPerPitch[1][2] +=1
        elif Injury =="Foot":
            InjuriesPerPitch[1][3]+=1
        elif Injury =="Heel":
            InjuriesPerPitch[1][4]+=1

def PrintInjuryPitchSummary():
    print("\nInjury Summary by Pitch Type:")
    print("--------------------------------------------------")
    print("Pitch Type: Natural")
    print(f"Knee: {InjuriesPerPitch[0][0]}, Ankle: {InjuriesPerPitch[0][1]}, Toes: {InjuriesPerPitch[0][2]}, Foot: {InjuriesPerPitch[0][3]}, Heel: {InjuriesPerPitch[0][4]}")
    print("--------------------------------------------------")
    print("Pitch Type: Synthetic")
    print(f"Knee: {InjuriesPerPitch[1][0]}, Ankle: {InjuriesPerPitch[1][1]}, Toes: {InjuriesPerPitch[1][2]}, Foot: {InjuriesPerPitch[1][3]}, Heel: {InjuriesPerPitch[1][4]}")



def plot_speed_vs_injuries(players):
    # Create a list to store speed values and the corresponding injury counts
    speeds = []
    injury_counts = []

    # Iterate through players and their injury records
    for player in players:
        for injury in player.InjuryRecord:
            speed = injury.speed  # Get the speed from the injury record

            if speed is not None:  # Ignore None values (where speed might be missing)
                speeds.append(speed)

    # Plotting the graph
    plt.figure(figsize=(10, 6))

    # Create a histogram (or bar plot) to show the number of injuries at each speed
    plt.hist(speeds, bins=20, color='blue', edgecolor='black')

    # Add title and labels
    plt.title("Injuries by Speed")
    plt.xlabel("Speed (yards /s)")
    plt.ylabel("Number of Injuries")
    
    # Show the plot
    plt.grid(True)
    plt.show()

csv_InjuryData = pd.read_csv("datasets/InjuryRecord.csv")
csv_InjuryData.info()
csv_PlayList = pd.read_csv("datasets/PlayList.csv")
csv_PlayList.info()

csv_PlayTrack = pd.read_csv("datasets/PlayerTrackData.csv")
csv_PlayTrack.info()

PlayerKeys = csv_InjuryData.PlayerKey.unique()
Players = []


for player_key in PlayerKeys:
    total_injuries = csv_InjuryData[csv_InjuryData['PlayerKey'] == player_key]
    playerInjuries = []
    roster = ""
    
    for index, inj in total_injuries.iterrows():
        play_info = csv_PlayList[csv_PlayList['PlayKey'] == inj['PlayKey']]

        if play_info.empty:
            print(f"PlayKey {inj['PlayKey']} not found in PlayList.")
            continue

        if 'RosterPosition' not in play_info.columns or play_info['RosterPosition'].values.size == 0:
            print(f"Missing RosterPosition for PlayKey {inj['PlayKey']}")
            continue

        # Correctly find matching PlayTrack information
        PlayTrackInfo = csv_PlayTrack[csv_PlayTrack['PlayKey'] == inj['PlayKey']]

        if PlayTrackInfo.empty:
            print(f"No track data found for PlayKey {inj['PlayKey']}")
            continue

        position = play_info['RosterPosition'].values[0].strip()
        roster = position
        body_part = inj['BodyPart']
        days_injured = toDays(check_dm_columns(inj))
        if days_injured == 6:
            if inj['Surface'] == "Synthetic":
                if body_part == "Knee":
                    knee.Syntetic1 +=1
                elif body_part == "Foot":
                    foot.Syntetic1+=1
                elif body_part == "Ankle":
                    ankle.Syntetic1 +=1
                elif body_part == "Toes":
                    toes.Syntetic1 +=1
                elif body_part == "Heel":
                    heel.Syntetic1 +=1
            else :
                if body_part == "Knee":
                    knee.Natural1 +=1
                elif body_part == "Foot":
                    foot.Natural1+=1
                elif body_part == "Ankle":
                    ankle.Natural1 +=1
                elif body_part == "Toes":
                    toes.Natural1 +=1
                elif body_part == "Heel":
                    heel.Natural1 +=1
        elif days_injured == 27:
             if inj['Surface'] == "Synthetic":
                if body_part == "Knee":
                    knee.Syntetic7 +=1
                elif body_part == "Foot":
                    foot.Syntetic7+=1
                elif body_part == "Ankle":
                    ankle.Syntetic7 +=1
                elif body_part == "Toes":
                    toes.Syntetic7 +=1
                elif body_part == "Heel":
                    heel.Syntetic7 +=1
             else :
                if body_part == "Knee":
                    knee.Natural7 +=1
                elif body_part == "Foot":
                    foot.Natural7+=1
                elif body_part == "Ankle":
                    ankle.Natural7 +=1
                elif body_part == "Toes":
                    toes.Natural7 +=1
                elif body_part == "Heel":
                    heel.Natural7 +=1
        elif days_injured == 41:
             if inj['Surface'] == "Synthetic":
                if body_part == "Knee":
                    knee.Syntetic28 +=1
                elif body_part == "Foot":
                    foot.Syntetic28 +=1
                elif body_part == "Ankle":
                    ankle.Syntetic28 +=1
                elif body_part == "Toes":
                    toes.Syntetic28 +=1
                elif body_part == "Heel":
                    heel.Syntetic28 +=1
             else :
                if body_part == "Knee":
                    knee.Natural28 +=1
                elif body_part == "Foot":
                    foot.Natural28+=1
                elif body_part == "Ankle":
                    ankle.Natural28 +=1
                elif body_part == "Toes":
                    toes.Natural28 +=1
                elif body_part == "Heel":
                    heel.Natural28 +=1
        elif days_injured == 60:
             if inj['Surface'] == "Synthetic":
                if body_part == "Knee":
                    knee.Syntetic42 +=1
                elif body_part == "Foot":
                    foot.Syntetic42 +=1
                elif body_part == "Ankle":
                    ankle.Syntetic42 +=1
                elif body_part == "Toes":
                    toes.Syntetic42 +=1
                elif body_part == "Heel":
                    heel.Syntetic42 +=1
             else :
                if body_part == "Knee":
                    knee.Natural42 +=1
                elif body_part == "Foot":
                    foot.Natural42+=1
                elif body_part == "Ankle":
                    ankle.Natural42 +=1
                elif body_part == "Toes":
                    toes.Natural42 +=1
                elif body_part == "Heel":
                    heel.Natural42 +=1
        
        # Safely get speed, use None if not available
        speed_inPlay = PlayTrackInfo['s'].values[0] if not PlayTrackInfo.empty else None
        
        print(f"Processing: Position={position}, BodyPart={body_part}, DaysInjured={days_injured}")

        injury = Injury(
        body_part,
        inj['Surface'],
        days_injured,
        inj['GameID'],
        inj['PlayKey'],
        play_info['StadiumType'].values[0],
        play_info['Temperature'].values[0],
        play_info['Weather'].values[0],
        play_info['PlayType'].values[0],
        speed_inPlay
    )
    playerInjuries.append(injury)
    # Pass the position as a string
    addInjuryToPosition(body_part, roster)
    
    player = Player(player_key, playerInjuries, roster)
    Players.append(player)

for player in Players:
    player.Print() 

print("Number of unique players :"+ str(len(Players))+ "\n")

synthetic =0
natural =0
for player in Players:
    for injury in player.InjuryRecord:
        if injury.Pitch == "Synthetic":
            synthetic = synthetic +1
            GetInjuryPerPitch("synthetic",injury.BodyPart)
        else:
            natural = natural +1
            GetInjuryPerPitch("natural",injury.BodyPart)


print("TOTAL INJURIES = "+str(synthetic+natural))
percentSynthetic = (synthetic/(synthetic+natural))*100
percentNatural = (natural/(synthetic+natural))*100

print(str(percentSynthetic)+ " percent of injuries happened on synthetic grass meanwhile "+ str(percentNatural)+" percent happened to natural grass")

serioutsAtSynthetic =0
serioutsAtNatural =0
for player in Players:
    for injury in player.InjuryRecord:
        if injury.Pitch == "Synthetic" and injury.DaysInjured ==60 :
            serioutsAtSynthetic = serioutsAtSynthetic +1
        elif injury.Pitch == "Natural" and injury.DaysInjured ==60:
            serioutsAtNatural = serioutsAtNatural +1

percentSynthetic = (serioutsAtSynthetic/(serioutsAtSynthetic+serioutsAtNatural))*100
percentNatural = (serioutsAtNatural/(serioutsAtSynthetic+serioutsAtNatural))*100            
print(str(percentSynthetic)+ " percent of serious injuries happened on synthetic grass meanwhile "+ str(percentNatural)+" percent happened to natural grass")
print(serioutsAtSynthetic)
print(serioutsAtNatural)
printInjuriesSummary()
PrintInjuryPitchSummary()
plot_speed_vs_injuries(Players)
#UniquePositions = csv_PlayList.RosterPosition.unique() 
#print("uniqur roster positions "+ UniquePositions) = 9
#UniqueBodyParts = csv_InjuryData.BodyPart.unique()
#print("unique body parts "+ UniqueBodyParts)


G = nx.Graph()

# Add nodes for each player position
positions = ["Quarterback", "Wide Receiver", "Linebacker", "Running Back",
              "Defensive Lineman", "Cornerback", "Offensive Lineman", "Kicker", "Other"]
for position in positions:
    G.add_node(position)

body_parts = ["Knee","Ankle","Toes","Foot","Heel"]

print(f"InjuriesPerPosition size: {len(InjuriesPerPosition)} x {len(InjuriesPerPosition[0])}")

# Print the positions list
print("Positions:", positions)

# Iterate through the InjuriesPerPosition list and print the values
for i in range(len(InjuriesPerPosition)):
    for j in range(len(InjuriesPerPosition[i])):
        print(f"InjuriesPerPosition[{i}][{j}]: {InjuriesPerPosition[i][j]}")

# Add edges between positions based on injury data
for i in range(len(positions)):
    for j in range(i+1, len(positions)):
        position1 = positions[i]
        position2 = positions[j]
        weight = 0
        for k in range(len(body_parts)):
            weight += InjuriesPerPosition[i][k] + InjuriesPerPosition[j][k]
        G.add_edge(position1, position2, weight=weight)
pos = nx.spring_layout(G)

# Visualize the position-based injury network graph
plt.figure(figsize=(10, 8))
nx.draw(G, pos, with_labels=True, node_color='lightblue', edge_color='gray', width=[G[u][v]['weight']*0.1 for u,v in G.edges()])
plt.title("Injury Network Graph")
plt.show()

# Create a bar plot for injuries by pitch type
plt.figure(figsize=(8, 6))
body_parts = ["Knee", "Ankle", "Toes", "Foot", "Heel"]

x = np.arange(len(body_parts))
width = 0.4

natural_injuries = [InjuriesPerPitch[0][i] for i in range(len(body_parts))]
synthetic_injuries = [InjuriesPerPitch[1][i] for i in range(len(body_parts))]

plt.bar(x - width/2, natural_injuries, width, label='Natural')
plt.bar(x + width/2, synthetic_injuries, width, label='Synthetic')

plt.xticks(x, body_parts)
plt.xlabel('Body Part')
plt.ylabel('Number of Injuries')
plt.title('Injuries by Pitch Type')
plt.legend()
plt.show()

multilayer_graph = {}

# Define the layers
layers = ['Position-Injury', 'Position-Speed', 'Injury-Environment']

# Initialize an empty graph for each layer
for layer in layers:
    multilayer_graph[layer] = nx.Graph()

for i, position in enumerate(positions):
    multilayer_graph['Position-Injury'].add_node(position, layer='Position')
    for j, injury in enumerate(body_parts):
        multilayer_graph['Position-Injury'].add_node(injury, layer='Injury')
        weight = InjuriesPerPosition[i][j]
        if weight > 0:
            multilayer_graph['Position-Injury'].add_edge(position, injury, weight=weight)

# Layer 2: Position to Speed relationships
for player in Players:
    multilayer_graph['Position-Speed'].add_node(player.roster, layer='Position')
    for injury in player.InjuryRecord:
        speed = injury.speed
        if speed is not None:
            multilayer_graph['Position-Speed'].add_node(f"Speed-{speed}", layer='Speed')
            multilayer_graph['Position-Speed'].add_edge(player.roster, f"Speed-{speed}", weight=1)

# Layer 3: Injury to Environmental conditions
environmental_factors = ['PitchType', 'Weather', 'StadiumType']
for player in Players:
    for injury in player.InjuryRecord:
        multilayer_graph['Injury-Environment'].add_node(injury.BodyPart, layer='Injury')
        multilayer_graph['Injury-Environment'].add_node(injury.Pitch, layer='PitchType')
        multilayer_graph['Injury-Environment'].add_edge(injury.BodyPart, injury.Pitch, weight=1)

        multilayer_graph['Injury-Environment'].add_node(injury.Weather, layer='Weather')
        multilayer_graph['Injury-Environment'].add_edge(injury.BodyPart, injury.Weather, weight=1)

        multilayer_graph['Injury-Environment'].add_node(injury.StadiumType, layer='StadiumType')
        multilayer_graph['Injury-Environment'].add_edge(injury.BodyPart, injury.StadiumType, weight=1)

# Visualization of Layers
for layer_name, graph in multilayer_graph.items():
    plt.figure(figsize=(10, 6))
    pos = nx.spring_layout(graph)
    nx.draw(graph, pos, with_labels=True, node_size=500, font_size=10, edge_color='blue', alpha=0.7)
    labels = nx.get_edge_attributes(graph, 'weight')
    nx.draw_networkx_edge_labels(graph, pos, edge_labels=labels)
    plt.title(f"Layer: {layer_name}")
    plt.show()


body_parts = ["Knee", "Ankle", "Toes", "Foot", "Heel"]
synthetic_data = [
    [knee.Syntetic1, knee.Syntetic7, knee.Syntetic28, knee.Syntetic42],
    [ankle.Syntetic1, ankle.Syntetic7, ankle.Syntetic28, ankle.Syntetic42],
    [toes.Syntetic1, toes.Syntetic7, toes.Syntetic28, toes.Syntetic42],
    [foot.Syntetic1, foot.Syntetic7, foot.Syntetic28, foot.Syntetic42],
    [heel.Syntetic1, heel.Syntetic7, heel.Syntetic28, heel.Syntetic42]
]
natural_data = [
    [knee.Natural1, knee.Natural7, knee.Natural28, knee.Natural42],
    [ankle.Natural1, ankle.Natural7, ankle.Natural28, ankle.Natural42],
    [toes.Natural1, toes.Natural7, toes.Natural28, toes.Natural42],
    [foot.Natural1, foot.Natural7, foot.Natural28, foot.Natural42],
    [heel.Natural1, heel.Natural7, heel.Natural28, heel.Natural42]
]

# Debugging prints to verify aggregated data
print("Synthetic Data:", synthetic_data)
print("Natural Data:", natural_data)

# Plot parameters
time_periods = ["1-6 Days", "7-27 Days", "28-40 Days", "41+ Days"]
x = np.arange(len(body_parts))  # the label locations
width = 0.2  # the width of the bars

# Plot for Synthetic Surface
fig, ax = plt.subplots(figsize=(12, 6))
for i, period in enumerate(time_periods):
    print(f"Plotting Synthetic - Period: {period}, Values: {[row[i] for row in synthetic_data]}")
    ax.bar(x + i * width, [row[i] for row in synthetic_data], width, label=f"Synthetic - {period}")

ax.set_xlabel("Body Parts")
ax.set_ylabel("Injury Count")
ax.set_title("Injury Count on Synthetic Surfaces")
ax.set_xticks(x + 1.5 * width)
ax.set_xticklabels(body_parts)
ax.legend()
plt.tight_layout()
plt.show()

# Plot for Natural Surface
fig, ax = plt.subplots(figsize=(12, 6))
for i, period in enumerate(time_periods):
    print(f"Plotting Natural - Period: {period}, Values: {[row[i] for row in natural_data]}")
    ax.bar(x + i * width, [row[i] for row in natural_data], width, label=f"Natural - {period}")

ax.set_xlabel("Body Parts")
ax.set_ylabel("Injury Count")
ax.set_title("Injury Count on Natural Surfaces")
ax.set_xticks(x + 1.5 * width)
ax.set_xticklabels(body_parts)
ax.legend()
plt.tight_layout()
plt.show()