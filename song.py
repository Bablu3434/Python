import sys,time 
lyrics = ['Walking alone beneath the stars.....',
          'Dreaming big, reaching far.',
          'Life is a road, I don\'t know why,',
          'But I keep moving, aiming high.']
delays = [0.5, 0.7, 0.6, 0.8]
def type_line(line):
    for char in line:
        print(char, end='', flush=True)
        time.sleep(0.05)
print()
time.sleep(2)
for i in range(len(lyrics)):
    type_line(lyrics[i])
    time.sleep(delays[i])
    print()