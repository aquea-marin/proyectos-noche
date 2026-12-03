CC=gcc
CFLAGS=-Wall -Wextra -O2 -std=c11
TARGET=dungeon

all: $(TARGET)

$(TARGET): dungeon.c
	$(CC) $(CFLAGS) -o $(TARGET) dungeon.c

run: $(TARGET)
	./$(TARGET)

clean:
	rm -f $(TARGET)

.PHONY: all run clean
