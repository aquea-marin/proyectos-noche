/*
 * Mini Dungeon - juego de terminal en C (ANSI/termios)
 * Compilar: make
 * Ejecutar: ./dungeon
 * Controles: WASD/flechas mover, q salir
 */
#define _DEFAULT_SOURCE
#define _XOPEN_SOURCE 700
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <unistd.h>
#include <termios.h>
#include <sys/select.h>

#define W 31
#define H 15
#define MAX_MON 8

typedef struct { int x,y,hp,alive; } Ent;
static char map[H][W+1];
static Ent player;
static Ent mons[MAX_MON];
static int mon_count = 0;
static int gold = 0;
static int level_num = 1;
static int msg_timer = 0;
static char msg[80] = "Explora la mazmorra. Encuentra el oro ($) y la salida (>).";
static struct termios orig;

static void restore(void){ tcsetattr(STDIN_FILENO,TCSAFLUSH,&orig); printf("\033[?25h\033[0m\033[2J\033[H"); }
static void raw_mode(void){
    tcgetattr(STDIN_FILENO,&orig); atexit(restore);
    struct termios r=orig; r.c_lflag &= ~(ECHO|ICANON); r.c_cc[VMIN]=0; r.c_cc[VTIME]=0;
    tcsetattr(STDIN_FILENO,TCSAFLUSH,&r);
    printf("\033[?25l");
}
static int kbhit(void){ struct timeval tv={0,0}; fd_set f; FD_ZERO(&f); FD_SET(0,&f); return select(1,&f,NULL,NULL,&tv)>0; }
static int read_key(void){
    unsigned char c;
    if(read(0,&c,1)!=1) return -1;
    if(c=='\033'){
        unsigned char s[2];
        if(read(0,&s[0],1)!=1) return 27;
        if(read(0,&s[1],1)!=1) return 27;
        if(s[0]=='['){
            if(s[1]=='A') return 'w';
            if(s[1]=='B') return 's';
            if(s[1]=='C') return 'd';
            if(s[1]=='D') return 'a';
        }
        return 27;
    }
    return c;
}

static int in_bounds(int x,int y){ return x>=0&&x<W&&y>=0&&y<H; }
static int walkable(int x,int y){ return in_bounds(x,y) && map[y][x] != '#'; }

static void carve_room(int x,int y,int rw,int rh){
    for(int j=y;j<y+rh && j<H-1;j++) for(int i=x;i<x+rw && i<W-1;i++) if(j>0&&i>0) map[j][i]='.';
}
static void gen_map(void){
    for(int y=0;y<H;y++){ for(int x=0;x<W;x++) map[y][x]='#'; map[y][W]='\0'; }
    int rooms = 5 + rand()%3;
    int px=1,py=1;
    for(int r=0;r<rooms;r++){
        int rw=4+rand()%5, rh=3+rand()%3;
        int rx=1+rand()%(W-rw-2), ry=1+rand()%(H-rh-2);
        carve_room(rx,ry,rw,rh);
        int cx=rx+rw/2, cy=ry+rh/2;
        if(r==0){ px=cx; py=cy; }
        else {
            int prevx=px, prevy=py; // connect roughly to previous room center-ish
            (void)prevx; (void)prevy;
        }
        // connect to center area for simplicity
        int tx=W/2, ty=H/2;
        int x=cx,y=cy;
        while(x!=tx){ map[y][x]='.'; x += (tx>x)?1:-1; }
        while(y!=ty){ map[y][x]='.'; y += (ty>y)?1:-1; }
        if(r==rooms-1) { map[cy][cx]='>'; }
        if(r>0 && rand()%2==0) { map[cy][cx+ (cx+1<W-1?1:-1)]='$'; }
    }
    // ensure player start
    map[py][px]='.';
    player.x=px; player.y=py; player.hp=10; player.alive=1;
    // place monsters
    mon_count = 3 + rand()%3 + level_num/2;
    if(mon_count>MAX_MON) mon_count=MAX_MON;
    for(int i=0;i<mon_count;i++){
        int mx,my,tries=0;
        do{ mx=1+rand()%(W-2); my=1+rand()%(H-2); tries++; }
        while((map[my][mx]!='.' || (mx==player.x&&my==player.y)) && tries<500);
        mons[i].x=mx; mons[i].y=my; mons[i].hp=2+rand()%3; mons[i].alive=1;
    }
}

static int monster_at(int x,int y){
    for(int i=0;i<mon_count;i++) if(mons[i].alive && mons[i].x==x && mons[i].y==y) return i;
    return -1;
}

static void set_msg(const char *s){ snprintf(msg,sizeof(msg),"%s",s); msg_timer=30; }

static void draw(void){
    printf("\033[H");
    printf("\033[1;36m=== MINI DUNGEON ===\033[0m  Nivel:%d  HP:\033[1;31m%d\033[0m  Oro:\033[1;33m%d\033[0m\n", level_num, player.hp, gold);
    for(int y=0;y<H;y++){
        for(int x=0;x<W;x++){
            char ch = map[y][x];
            int mi = monster_at(x,y);
            if(player.x==x && player.y==y){ printf("\033[1;32m@\033[0m"); }
            else if(mi>=0){ printf("\033[1;31mM\033[0m"); }
            else if(ch=='#'){ printf("\033[90m#\033[0m"); }
            else if(ch=='$'){ printf("\033[1;33m$\033[0m"); }
            else if(ch=='>'){ printf("\033[1;35m>\033[0m"); }
            else { printf("%c", ch); }
        }
        printf("\n");
    }
    printf("\033[K%s\n", msg);
    printf("\033[K\033[90mWASD/flechas: mover | q: salir\033[0m\n");
    fflush(stdout);
}

static void move_monsters(void){
    for(int i=0;i<mon_count;i++){
        Ent *m=&mons[i]; if(!m->alive) continue;
        int dx=0,dy=0;
        int dist = abs(player.x-m->x)+abs(player.y-m->y);
        if(dist<=6){
            if(player.x<m->x) dx=-1; else if(player.x>m->x) dx=1;
            if(player.y<m->y) dy=-1; else if(player.y>m->y) dy=1;
            if(rand()%2==0){ if(dx!=0) dy=0; else dx=0; } else { if(dy!=0) dx=0; else dy=0; }
        } else {
            int r=rand()%5; if(r==0)dx=-1; if(r==1)dx=1; if(r==2)dy=-1; if(r==3)dy=1;
        }
        int nx=m->x+dx, ny=m->y+dy;
        if(nx==player.x && ny==player.y){
            player.hp--; set_msg("\033[1;31mUn monstruo te golpea! -1 HP\033[0m");
            continue;
        }
        if(walkable(nx,ny) && monster_at(nx,ny)<0){
            m->x=nx; m->y=ny;
        }
    }
}

static int player_move(int dx,int dy){
    int nx=player.x+dx, ny=player.y+dy;
    int mi = monster_at(nx,ny);
    if(mi>=0){
        mons[mi].hp--;
        if(mons[mi].hp<=0){ mons[mi].alive=0; gold+=2; set_msg("\033[1;32mDerrotaste un monstruo! +2 oro\033[0m"); }
        else set_msg("Golpeas al monstruo.");
        return 1;
    }
    if(!walkable(nx,ny)) return 0;
    player.x=nx; player.y=ny;
    char t = map[ny][nx];
    if(t=='$'){ gold+=5; map[ny][nx]='.'; set_msg("\033[1;33mEncontraste oro! +5\033[0m"); }
    else if(t=='>'){
        level_num++;
        set_msg("Bajas al siguiente nivel...");
        gen_map();
        return 2;
    }
    return 1;
}

int main(void){
    srand((unsigned)time(NULL) ^ (unsigned)getpid());
    raw_mode();
    printf("\033[2J\033[H");
    gen_map();
    int running=1;
    while(running && player.hp>0){
        draw();
        if(msg_timer>0) msg_timer--;
        if(kbhit()){
            int k = read_key();
            int acted=0;
            if(k=='q' || k=='Q') running=0;
            else if(k=='w'||k=='W') acted=player_move(0,-1);
            else if(k=='s'||k=='S') acted=player_move(0,1);
            else if(k=='a'||k=='A') acted=player_move(-1,0);
            else if(k=='d'||k=='D') acted=player_move(1,0);
            if(acted==1) move_monsters();
        }
        usleep(30000);
    }
    restore();
    if(player.hp<=0) printf("Has muerto en la mazmorra. Nivel: %d, Oro: %d\n", level_num, gold);
    else printf("Salida. Nivel: %d, Oro: %d\n", level_num, gold);
    return 0;
}
