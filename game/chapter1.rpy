init python:
    def countdown(st, at, length=50.0):
        remaining = max(0.0, length - st)
        return Text("%.1f" % remaining, color="#ff4444", size=40, bold=True), 0.1

default quiz_score    = 0
default quiz_total    = 7
default boss_hp       = 3
default boss_attempts = 0
default fase1_benar   = 0
default fase2_benar   = 0
default fase3_benar   = 0

screen timer_screen(length=50.0):
    timer length action Jump("waktu_habis_boss")
    add DynamicDisplayable(countdown, length=length) xalign 0.92 yalign 0.05

screen radar_roh_screen(level=0):
    $ img_radar = "images/ASSET/RADAR ROH/radar roh #%s.png" % level
    add img_radar at efek_kedip_radar
        
    timer 2.0 action Hide("radar_roh_screen")

screen state_roh_screen(state="tenang"):
    $ img_state = "images/ASSET/STATE ROH/%s.png" % state
    add img_state at efek_kedip_state
        
    timer 2.0 action Hide("state_roh_screen")

screen panel_coding(border="border1", show_error=False):
    if show_error:
        add "images/ASSET/PANEL CODING/border_error.png" xalign 0.5 yalign 0.5 zoom 0.6
    else:
        add "images/ASSET/PANEL CODING/[border].png" xalign 0.5 yalign 0.5 zoom 0.6
    imagebutton:
        idle "images/ASSET/PANEL CODING/button_run.png"
        hover "images/ASSET/PANEL CODING/button_run.png"
        at transform:
            zoom 0.35
            xalign 0.72 
            yalign 0.78
        action Return(True)

screen feedback_screen(result="berhasil"):
    add "images/ASSET/FEEDBACK VISUAL/[result].png" xalign 0.5 yalign 0.5 zoom 0.55
    timer 1.5 action Hide("feedback_screen")

transform kalah_fadein:
    alpha 0.0 yoffset 40
    linear 0.6 alpha 1.0 yoffset 0

transform kalah_title_in:
    alpha 0.0 yoffset -20
    linear 0.5 alpha 1.0 yoffset 0

screen kalah_boss_screen():
    add "images/BG/bg cave.png" zoom 1.0 at kalah_fadein

    vbox:
        xalign 0.5 yalign 0.45 spacing 50
        at kalah_title_in

        text "Kamu Kalah..." size 52 color "#ff4444" xalign 0.5

        hbox:
            xalign 0.5 spacing 60
            imagebutton:
                idle  "images/ASSET/KALAH BOSS MENU/button_restart.png"
                hover "images/ASSET/KALAH BOSS MENU/button_restart.png"
                at transform:
                    zoom 0.5
                action Return("restart")
            imagebutton:
                idle  "images/ASSET/KALAH BOSS MENU/button_kembali ke menu.png"
                hover "images/ASSET/KALAH BOSS MENU/button_kembali ke menu.png"
                at transform:
                    zoom 0.5
                action Return("menu")

screen soal_panel(nomor="1", tema="", kode="", pertanyaan=""):
    add "#000000aa"

    frame:
        xalign 0.5
        yalign 0.3
        xsize 820
        xpadding 36
        ypadding 30
        background Frame("#111318ee", 12, 12)

        vbox:
            spacing 20
            xfill True

            vbox:
                spacing 6
                xfill True

                hbox:
                    spacing 10
                    xfill True
                    text "⚔ SERANGAN DATA":
                        size 12
                        color "#c8a96e"
                        kerning 3.0
                        yalign 0.5
                    text "#[nomor]":
                        size 12
                        color "#c8a96e"
                        bold True
                        yalign 0.5

                text "[tema]":
                    size 22
                    color "#f5ead8"
                    bold True

                frame:
                    background "#c8a96e55"
                    xfill True
                    ysize 1

            if kode != "":
                frame:
                    background "#0d1117"
                    xfill True
                    xpadding 18
                    ypadding 14
                    left_margin 0
                    text "[kode]":
                        size 18
                        color "#79c0ff"
                        font "gui/font/SourceCodePro-Regular.ttf"
                        line_spacing 8

            text "[pertanyaan]":
                size 19
                color "#e0e0e0"
                xalign 0.5
                text_align 0.5
                line_spacing 4


screen dialog_choice_hint(mode="cari"):
    if mode == "cari":
        add "images/ASSET/DIALOG CHOICE/cari informasi.png" xalign 0.85 yalign 0.85 zoom 0.28
    else:
        add "images/ASSET/DIALOG CHOICE/serap roh.png"      xalign 0.85 yalign 0.85 zoom 0.28


define k  = Character("Kreswara",      color="#5bc8ff")
define a  = Character("AS-LEEN",       color="#c3b1e1")
define i  = Character("Ibu Kreswara",  color="#f5c8a0")
define b  = Character("Bapak Kreswara",color="#e07050")
define d  = Character("Damar",         color="#80d4a0")
define nr = Character(None, what_style="centered_text")
define bc = Character("Buta Cakil",    color="#ff3333")
define dur = Character("Duryodana",    color="#B4C452")

image k_normal:
    im.Scale("images/kreswara/kreswara_normal.png", 750, 1500)
image k_smile:
    im.Scale("images/kreswara/kreswara_smile.png", 750, 1500)
image k_talk:
    im.Scale("images/kreswara/kreswara_talk.png", 750, 1500)
image k_angry:
    im.Scale("images/kreswara/kreswara_angry.png", 750, 1500)
image k_angrytalk:
    im.Scale("images/kreswara/kreswara_angrytalk.png", 750, 1500)
image k_think:
    im.Scale("images/kreswara/kreswara_thinking.png", 750, 1500)

image a_normal:
    im.Scale("images/asleen/asleen_normal.png", 850, 1600)
image a_talk:
    im.Scale("images/asleen/asleen_talk.png", 850, 1600)
image a_racuntalk:
    im.Scale("/images/asleen/kena racun kesakitan+ngomong .png", 850, 1600)
image a_racun:
    im.Scale("game/images/asleen/kena racun.png", 850, 1600)
image ibu_k:
    im.Scale("images/NPC/NPC_Kreswara Mother.png", 750, 1500)
image bpk_k:
    im.Scale("images/NPC/NPC_Kreswara Father.png", 850, 1700)
image damar:
    im.Scale("images/NPC/NPC_Damar.png", 850, 1900)

image bc_normal:
    im.Scale("images/BOSS/Buta cakil/butacakil_normal.png", 750, 1600)
image bc_talk:
    im.Scale("images/BOSS/Buta cakil/butacakil_talk.png", 750, 1600)

image dur_talk:
    im.Scale("images/BOSS/BOSS/Duryodana/Duryodana_.png", 750, 1600)

image bg_desa_siang       = im.Scale("images/BG/rumah kreswara ketika siang hari.png", 1920, 1080)    
image bg_desa_malam       = im.Scale("images/BG/rumah kreswara malam.png", 1920, 1080)        
image bg_ruangan_siang    = im.Scale("images/BG/DALAM RUMAH KRESWARA  (SIANG).png", 1920, 1080) 
image bg_ruangan_malam    = im.Scale("images/BG/DALAM RUMAH KRESWARA (MALAM).png", 1920, 1080)
image bg_cod              = im.Scale("images/BG/Kreswara menuju pulang ke rumah .png", 1920, 1080)     
image bg_panggung         = im.Scale("images/BG/panggung wayang .png", 1920, 1080) 
image bg_panggung_khusus  = im.Scale("images/BG/Wara melihat Bapaknya Jadi dalang.png", 1920, 1080)
image bg_rakit_pupils     = im.Scale("images/BG/Kreswara Rakit Pupils.png", 1920, 1080)
image bg_perpus           = im.Scale("images/BG/perpustakaan desa malam hari.png", 1920, 1080)
image bg_masuk_pupils     = im.Scale("images/BG/KRESWARA BERADA DI PERPUSTAKAAN MENGGUNAKAN PUPILS(1).png", 1920, 1080)
image bg_dunia_lain       = im.Scale("images/BG/desa digital + anomali .png", 1920, 1080)
image bg_versus           = im.Scale("images/BG/KRESWARA LAWAN BUTA CAKIL.png", 1920, 1080)
image bg_menang           = im.Scale("images/BG/KRESWARA MENGALAHKAN BUTA CAKIL.png", 1920, 1080)
image bg_waraobatiasleen  = im.Scale("images/BG/wara mengobati as-leen.png", 1920, 1080)


image bg_batu             = im.Scale("images/BG/AWAL.png", 1920, 1080)
image bg_taman            = im.Scale("images/BG/TAMAN.png", 1920, 1080)
image bg_tamantimer       = im.Scale("images/BG/TIMER.png", 1920, 1080)
image bg_desa_replika     = im.Scale("images/BG/desa replika.png", 1920, 1080)
image bg_desa_replikawara = im.Scale("images/BG/wara dan as-leen berjalan ke replikasi desa wara V2 .png", 1920, 1080)
image bg_gelut            = im.Scale("images/BG/wara dan as-leen tiba di depan istana duryadana .png", 1920, 1080)
image bg_duryodana        = im.Scale("images/BG/wara dan as-leen bertemu duryodana.png", 1920, 1080)
image bg_versus_dur       = im.Scale("images/BG/wara melawan duryodana di arena battle .png", 1920, 1080)
image bg_kerajaan         = im.Scale("images/BG/Kerajaan duryodana.png", 1920, 1080)
image bg_istana_duryodana = im.Scale("images/BG/tanah hancur.png", 1920, 1080)
image bg_menang_dur       = im.Scale("images/BG/wara mengalahkan duryodana .png", 1920, 1080)
image bg_langit_jingga_virtual = im.Scale("images/BG/langit senja setelah kemenangan melawan duryodana .png", 1920, 1080)

image effect_1 = Movie(play="images/EFFECT/1.webm", loop=True, size=(1920, 3413))
image effect_2 = Movie(play="images/EFFECT/2.webm", loop=True, size=(1920, 3413))
image effect_3 = Movie(play="images/EFFECT/3.webm", loop=True, size=(1920, 3413))
image effect_4 = Movie(play="images/EFFECT/4.webm", loop=True, size=(1920, 3413))
image effect_5 = Movie(play="images/EFFECT/5.webm", loop=True, size=(1920, 3413))
image effect_6 = Movie(play="images/EFFECT/6.webm", loop=True, size=(1920, 3413))
image effect_7 = Movie(play="images/EFFECT/7.webm", loop=True, size=(1920, 3413))
image effect_8 = Movie(play="images/EFFECT/8.webm", loop=True, size=(1920, 3413))
image effect_9 = Movie(play="images/EFFECT/9.webm", loop=True, size=(1920, 3413))

label chapter1_full:

    play music "audio/backsound/Chapter 1/game/audio/backsound/alexguz-the-wild-tribal-war_full_vocal_version-ethnic-east-african-386467.mp3" fadein 2.0

    scene bg_batu with dissolve
    
    play sound "audio/sfx/chapter 1/1.suara Gentle Wind.mp3" loop
    play sound "audio/sfx/chapter 1/morganfilm-walking-on-stone-beach-168152 2.mp3" loop 
    
    nr "Kreswara dan AS-LEEN kini melanjutkan perjalanannya setelah semua yang terjadi"
 
    nr "dengan objektif baru: mencari bunga anggrek yang AS-LEEN sebut bisa menetralkan racun"
    nr "yang perlahan-lahan bisa saja menghancurkannya."

    show k_talk at Position(xalign=0.5, yalign=0.3) with dissolve
    k "Bertahanlah sebentar lagi. Aku kan menemukan bunga itu."
    hide k_talk

    show a_racuntalk at Position(xalign=0.5, yalign=0.3) with dissolve
    a "B-baik... tapi tolong segera temukan bunganya, Wara."
    hide a_racuntalk

    stop sound

    scene bg_taman with dissolve
    play music "audio/backsound/Chapter 1/rubyzephyr-fantasy-rpg-exploration-v2-461303.mp3"

    nr "Mereka tiba di sebuah taman yang dipenuhi banyak bunga-bunga kecil."
    nr "Seluruh jenis bunga anggrek ada di sana."
    nr "Wangi yang khas dari bunga anggrek semerbak masuk ke dalam hidung mereka berdua."

    show k_smile at Position(xalign=0.5, yalign=0.3) with dissolve
    k "Tempat apa ini? I-ini indah sekali..."
    hide k_smile
    
    nr "Setelah Wara menelusuri tempat itu, ia baru menyadari terdapat sebuah timer"
    
    stop sound
    
    scene bg_tamantimer with dissolve
    
    nr "yang berbentuk bulat berada di tengah lapangan."

    stop music
    
    play music "audio/sfx/chapter 1/3.suara Soft chime ambience.mp3" 
    play sound "audio/sfx/chapter 1/4.suara Futuristic countdown.mp3" loop
    
    show k_think at Position(xalign=0.5, yalign=0.3) with dissolve
    k "Sebuah timer? Untuk apa timer itu?"
    hide k_think

    show a_racuntalk at Position(xalign=0.5, yalign=0.3) with dissolve
    a "Wara, segera temukan bunganya. Aku mungkin tak akan bertahan lama lagi."
    hide a_racuntalk

    show k_talk at Position(xalign=0.5, yalign=0.3) with dissolve
    k "AS-LEEN bertahanlah. Aku akan mencarikan bunga itu."
    hide k_talk

    show a_racuntalk at Position(xalign=0.5, yalign=0.3) with dissolve
    a "Namun kau harus berhati-hati dalam memilih bunga."
    a "Kau hanya memiliki beberapa kesempatan saja."
    a "Jika salah, kau bisa menerima serangan dari bunga anggrek itu."
    hide a_racuntalk

    show k_talk at Position(xalign=0.5, yalign=0.3) with dissolve
    k "Baiklah, aku akan mengambil beberapa bunga. Semoga instingku benar."
    hide k_talk
    
    nr "Kreswara menghampiri taman bunga tersebut, lalu memetik beberapa bunga"
    
    play sound "audio/sfx/chapter 1/5.suara Petal rustle1.mp3" loop
    
    nr "yang ia yakini adalah obat untuk menetralisir racun tersebut."

    show k_smile at Position(xalign=0.5, yalign=0.3) with dissolve
    k "Baiklah... mungkin ini sudah cukup dan aku yakin salah satu bunga ini"
    k "yang akan menetralisir racunnya..."
    k "AS-LEEN, aku akan menyelamatkanmu!"
    hide k_smile

    stop sound
   
    play sound "audio/sfx/chapter 1/6.suara Fast footsteps.mp3" loop

    nr "Wara berlari sekencang-kencangnya ke arah AS-LEEN untuk memberikan obat tersebut."
    
    stop sound
    
    show a_racuntalk at Position(xalign=0.5, yalign=0.3) with dissolve
    a "Apakah kau sudah menemukan bunganya?"
    hide a_racuntalk

    show k_talk at Position(xalign=0.5, yalign=0.3) with dissolve
    k "Aku sudah mengambil beberapa bunga. Semoga saja aku benar."
    hide k_talk

    nr "Dengan perlahan Kreswara mengelus rambut hitam cantik AS-LEEN."
    nr "Kreswara memasukkan bunga anggrek itu ke dalam mulut AS-LEEN."
    nr "Namun pada percobaan pertama ia tak sengaja memasukkan bunga yang salah."

    show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
    k "Aghhh...!"
    hide k_angrytalk

    show a_racuntalk at Position(xalign=0.5, yalign=0.3) with dissolve
    a "Kau memilih bunga yang salah, Wara. Coba bunga lainnya."
    hide a_racuntalk

    stop sound

    scene bg_waraobatiasleen with dissolve

    play sound "audio/sfx/chapter 1/brvhrtz-heartbeat-01-brvhrtz-225058.mp3" loop

    nr "Detuk jantung yang begitu keras terdengar."
    nr "Namun ia tidak memiliki banyak waktu untuk menggubris hal itu."
    
    stop sound
    
    play sound "audio/sfx/chapter 1/10.suara Healing Magic.mp3" loop
    
    nr "Bunga kedua yang dipilih Wara ternyata adalah bunga yang tepat."

    stop sound

    play sound "audio/sfx/chapter 1/6.suara Heavy breathing1.mp3" loop
    
    a "Emhh..."

    k "A-ada apa AS-LEEN?"

    stop music
    
    play music "audio/sfx/chapter 1/7.suara Calm emotional ambience.mp3" loop
    
    a "Kau memilih bunga yang benar. Tubuhku sekarang bisa menetralisir racun ini."

    k "Baiklah... jika kamu membutuhkan sesuatu, katakan saja padaku."
    k "Aku akan selalu ada di sini."    

    scene bg_taman with dissolve

    nr "Kreswara terdiam sejenak.."
    nr "Di dalam diam itu, Kreswara memikirkan sebuah hal yang terus mengganjalnya dari tadi."
    nr "Ia merasakan ketakutan dan keraguan."
    nr "Yang ditakutkan bukan kekalahan, melainkan kehilangan seseorang yang sangat ia jaga—"
    nr "seseorang itu adalah AS-LEEN."

    show k_talk at Position(xalign=0.5, yalign=0.3), napas_berat with dissolve
    k "AS-LEEN, apakah jika semua ini berakhir aku akan masih bisa melihatmu?"
    k "Aku sangat khawatir dengan itu."
    k "A-aku tak ingin kehilangan kamu. Sungguh."
    hide k_talk
    
    show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
    a "Aku pun khawatir denganmu, Wara..."
    a "Siapa yang akan menasehatimu saat kau sedang ceroboh."
    hide a_talk

    show k_think at Position(xalign=0.5, yalign=0.3), getar with dissolve
    k "(Terkejut)\nWara menyadari AS-LEEN telah memahami kekhawatiran yang ia rasakan."
    hide k_think

    show a_talk at Position(xalign=0.5, yalign=0.3), napas_berat with dissolve
    a "Aku sebagai AI dan pemandu dunia buatan ini mengetahui semua sejarah penting"
    a "yang dialami oleh seluruh manusia."
    a "Aku sangat mengerti seberapa banyak manusia yang gugur demi negaranya."
    a "Aku tidak mengetahui kenapa manusia membela sebuah negara yang bahkan sering mereka keluhkan."
    a "Aku bisa mendengar dan mendapat seluruh informasi itu, namun aku tak pernah menjadi salah satunya."
    hide a_talk
    
    show k_talk at Position(xalign=0.5, yalign=0.3) with dissolve
    k "Apakah kau selama ini mencoba untuk memahami seluruh emosi manusia?"
    hide k_talk

    show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
    a "I-iya. Namun aku belum memahami sepenuhnya."
    hide a_talk

    show k_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
    k "Mustahil bagimu untuk bisa mengerti keseluruhan tentang emosi manusia..."
    k "bahkan manusia satu dan yang lainnya pun tidak paham sepenuhnya."
    k "Namun itulah yang menjadi menarik..."
    k "Kita bisa memahami emosi manusia lainnya dengan menjalin hubungan"
    k "ataupun komunikasi dengan manusia tersebut."
    hide k_talk

    show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
    a "Aku tidak tahu kenapa seorang manusia melindungi mati-matian seorang kecerdasan buatan"
    a "yang bahkan jika tidak diberi perintah maka dia tidak akan melakukan apapun."
    hide a_talk

    show k_think at Position(xalign=0.5, yalign=0.3) with dissolve
    k "AS-LEEN..."
    k "Apakah kau percaya bahwa seorang manusia akan mengadopsi beberapa kebiasaan"
    k "yang dimiliki oleh orang yang mereka sayang?"
    hide k_think

    show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
    a "Iya, aku percaya akan hal itu."
    a "Namun diriku pribadi tak tahu rasanya mengalami itu."
    hide a_talk

    show k_smile at Position(xalign=0.5, yalign=0.3) with dissolve
    k "\"Apakah kamu benar-benar merasakan apa yang aku rasakan?\""
    k "\"Bukan sebagai AI ataupun karena semua kejadian ini,\""
    k "\"melainkan karena sejak awal mata kita bertemu.\""
    k "\"Bagaimana saat tatapan kita seolah menahan waktu hanya untuk saling memandang,\""
    k "\"sembari perlahan-lahan mengingat bentuk wajah masing-masing?\""
    hide k_smile

    show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
    a "I-iya, aku juga."
    hide a_talk

    show k_talk at Position(xalign=0.5, yalign=0.3) with dissolve
    k "Kalau sudah begitu ya tidak apa-apa..."
    k "Itu berarti sejauh apapun kita berpisah, selama apapun kita tidak bertukar kata,"
    k "diri kita sudah terpatri di jiwa masing-masing,"
    k "layaknya sudah menjadi kehidupan tersendiri, lalu bernapas dengan esensi kehidupan kita bersama."
    hide k_talk

    nr "Wara tiba-tiba mengambil posisi push-up secara tiba-tiba. AS-LEEN pun kebingungan."

    show a_talk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
    a "Apa yang sedang kau lakukan, Wara?"
    hide a_talk

    show k_smile at Position(xalign=0.5, yalign=0.3) with dissolve
    k "(Sambil berbalik)\nAku sedang mempersiapkan untuk melawan boss selanjutnya...."
    hide k_smile

    nr "AS-LEEN yang merasa itu adalah hal yang datang tiba-tiba, tertawa."
    nr "Suara lembut, anggun, dan kaku yang selama ini melekat padanya"
    nr "kini berubah menjadi suara tawa bahagia karena ulah seorang pria."

    play sound "audio/sfx/chapter 1/freesound_community-girl-laugh-6689.mp3"

    show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
    a "HAHAHAHAHAHA. Kamu sangat lucu, Wara."
    hide a_talk

    nr "Mendengar tawa itu, hati Wara seolah diikat oleh tali yang begitu kencang—"
    nr "tali yang hanya mengikat hatinya agar terus mengingat satu sosok, yaitu AS-LEEN."

    show k_talk at Position(xalign=0.5, yalign=0.3) with dissolve
    k "Ayo kita pergi sekarang."
    hide k_talk

    play sound "audio/sfx/chapter 1/Walking on the stone-yoyosound.com.mp3"

    scene bg_desa_replikawara with dissolve
    
    play music "audio/backsound/Chapter 4/desa_replika.mp3" fadein 1.5

    nr "Wara memegang erat jari-jemari AS-LEEN. Mereka tiba di sebuah desa."
    nr "Desa yang mereka temui ini sangat familiar namun dengan suasana gelap di tiap sudutnya."
    nr "Terdapat beberapa glitch di beberapa tempatnya."

    stop sound
    play sound "audio/sfx/chapter 1/8.suara Sudden dark pulse1.mp3" loop
    
    
    scene bg_desa_replika with dissolve
    
    k "Apakah ini desaku? Tapi kenapa suasananya suram seperti ini?"
    
    a "Tidak... ini hanya replika."

    nr "Kreswara dan AS-LEEN berjalan beriringan hingga menyadari bangunan besar"
    nr "menyerupai istana kerajaan zaman dahulu yang megah di arah utara desa."
    nr "Suasana di sekitarnya terasa begitu menyeramkan dan membuat waswas."

    play sound "audio/sfx/chapter 1/soundreality-thunder-sound-375727.mp3"

    show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
    a "Wara, hati-hati ada data roh yang menghadang."
    hide a_talk

    show k_smile at Position(xalign=0.5, yalign=0.3) with dissolve
    k "Santai aja. Hitung-hitung pemanasan kan."
    hide k_smile

    stop sound

    scene bg_desa_replika with dissolve

    nr "── Sesi Pertarungan Data Roh ──"
    nr "Pertarungan berlalu begitu saja. Beberapa rintangan muncul di berbagai sudut,"
    nr "tetapi hal itu tidak membuat Kreswara dan AS-LEEN menyerah."

    nr "Perjalanan terhenti sebentar ketika AS-LEEN tampak penasaran terhadap struktur"
    nr "bangunan di sekitarnya—bagaimana kaki telanjangnya menginjak tekstur tanah,"
    nr "bagaimana hidungnya bisa merasakan dinginnya udara, dan bagaimana untuk pertama kalinya"
    nr "telinganya mendengar suara jangkrik malam secara langsung, bukan melalui data."

    stop music
    play sound "audio/sfx/chapter 1/1.suara jangkrik.mp3" loop

    show k_smile at Position(xalign=0.5, yalign=0.3) with dissolve
    k "Kayaknya asyik tuh. Bagaimana rasanya?"
    k "Maksudku, bagaimana rasanya mencoba berbaur dengan kehidupan, AS-LEEN?"
    hide k_smile

    show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
    a "Rasanya cukup aneh. Aneh yang menenangkan maksudku."
    a "Dan... sedikit gatal kakiku saat menyentuh tanah."
    hide a_talk

    show k_smile at Position(xalign=0.5, yalign=0.3), napas_berat with dissolve
    k "(Tersenyum melihat AS-LEEN merasakan hal baru untuk pertama kalinya)"
    hide k_smile

    stop sound
    play sound "audio/sfx/chapter 1/soundreality-thunder-sound-375727.mp3" loop

    show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
    a "Wara, kita harus segera menyelesaikan ini."
    a "Makin lama kelamaan ada pergerakan asing yang aku deteksi di sini."
    a "Dunia ini sepertinya perlahan mulai rusak untuk memasuki data di dunia nyata."
    hide a_talk

    stop sound
    stop music
    
    play music "audio/sfx/chapter 1/sarthakraj_308-heavy-wind-storm-326096.mp3" loop
    play sound "audio/sfx/chapter 1/morganfilm-walking-on-stone-beach-168152 2.mp3" loop

    nr "Mereka segera bergegas menuju bangunan itu, berusaha tetap bersama"
    
    stop music
    stop sound

    play sound "audio/sfx/chapter 1/8.suara Sudden dark pulse.mp3" loop
    scene bg_gelut with dissolve 
    
    k "..."
    k "tchh..."
    
    nr "dan menghindari sambaran guntur dari langit."
    nr "Akhirnya mereka sampai setelah menaiki tangga yang cukup panjang."

    scene bg_duryodana with dissolve      

    nr "Di sana, sudah ada seorang lelaki bertubuh tegap dan gagah yang menunggu mereka"
    nr "sambil duduk di kursi singgasana."
    nr "Segala hal di sekelilingnya mencerminkan kemewahan—entah dari hartanya"
    nr "ataupun kesombongannya yang seolah mampu membelah langit."
    nr "Perlahan, tubuhnya meninggalkan singgasana untuk menghadapi Kreswara dan AS-LEEN."

    stop sound
    play sound "audio/sfx/chapter 1/9.suara Tension Rise.mp3" loop
    
    scene bg_kerajaan with dissolve
    
    show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
    a "Duryodana."
    hide a_talk

    stop sound
    play music "audio/backsound/Chapter 1/surprising_media-spatial-fantasy-455240.mp3" loop

    show dur_talk at Position(xalign=0.5, yalign=0.2), napas_berat with dissolve
    dur "Sudah menjadi kewajiban bagi makhluk fana seperti kalian"
    dur "untuk mengingat kisah kemegahan yang tertanam dalam namaku yang agung."
    dur "Dan merupakan sebuah kenistaan bagi kalian yang berani memiliki nyali"
    dur "untuk menatapku dengan mata rapuh penuh tantangan seperti itu."
    dur "\"Namun, jangan khawatir. Tatapan itu masih bisa kalian simpan dengan bangga—"
    dur "tentu saja di bawah kakiku, agar kalian dapat menyaksikan kekuasaanku"
    dur "membentangkan suaranya hingga ke dunia yang berada di balik tempat ini.\""
    hide dur_talk

    show k_angrytalk at Position(xalign=0.5, yalign=0.3) with dissolve
    k "J-jadi kau ingin menghancurkan dunia nyata juga!?"
    hide k_angrytalk

    show dur_talk at Position(xalign=0.5, yalign=0.2) with dissolve
    dur "Menghancurkan adalah kata yang terlalu kasar, terlalu vulgar bagi kekuasaanku."
    dur "Aku lebih menyukai kata... pemimpin."
    dur "Ya, pemimpin. Sebuah sebutan yang selalu cocok untuk diriku yang hebat ini."
    dur "Tak sia-sia adikku memberiku informasi tentang dunia yang lebih luas."
    dur "Sayangnya, dia harus berakhir di tangan kotor kalian."
    dur "Namun tidak perlu khawatir—kekalahan kalian akan menjadi saksi atas dendamnya."
    dur "Hanya orang-orang tak tahu diri seperti musuh-musuhku terdahulu"
    dur "yang selalu berusaha menghalangiku, orang berlima tak tahu diri itu."
    hide dur_talk

    show k_angrytalk at Position(xalign=0.5, yalign=0.3) with dissolve
    k "Kepemimpinanmu hanya akan berakhir di tanganku—"
    k "diremukkan dan dirobek seperti kertas tak berdaya!"
    hide k_angrytalk

    show dur_talk at Position(xalign=0.5, yalign=0.2) with dissolve
    dur "Lancang juga kau."
    hide dur_talk
    
    show screen radar_roh_screen(level=4)
    pause 2.5

    show screen state_roh_screen("WASPADA")
    pause 2.5


label boss_duryodana_start:
    stop music fadeout 0.5
    play music "audio/backsound/Chapter 1/backgroundmusicmaster-bossroom-battle-431358.mp3" fadein 1.0
    $ boss_hp       = 3
    $ boss_attempts += 1
    $ fase1_benar   = 0
    $ fase2_benar   = 0
    $ fase3_benar   = 0

    scene bg_versus_dur with dissolve
    play sound "audio/sfx/chapter 4/8.suara glitch digital.mp3"

    stop sound

    nr "── FASE 1: Kekuatan Sejati ──"

    scene bg_istana_duryodana with dissolve
    
    show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
    a "Wara, dia adalah Duryodana! Entitas terakhir yang mengunci wayang."
    a "Kesombongannya adalah tamengnya. Jawab serangannya dengan tepat!"
    hide a_talk

    show k_angrytalk at Position(xalign=0.5, yalign=0.3) with dissolve
    k "Ini pertarungan terakhir. Aku tidak akan mundur sekarang."
    hide k_angrytalk


label soal_ch4_1:
    show screen soal_panel(
        nomor="1",
        tema="Python – String & List",
        kode="kalimat = 'Belajar Python Itu Seru'\nkata = kalimat.split()\nprint(len(kata))\nprint(kata[0].upper())",
        pertanyaan="Apa output dari kode di atas?"
    )

    menu:
        "3 dan BELAJAR":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Bukan 3! split() memecah SEMUA kata—ada 4!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Hitung lagi kata-kata di kalimat itu, Wara. Coba soal cadangan dulu!"
            hide a_talk
            jump cadangan_ch4_1

        "3 dan belajar":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Salah dua-duanya! Jumlah kata bukan 3, dan .upper() mengubah ke HURUF BESAR!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "split() itu memecah per spasi, dan upper() membuat semua huruf kapital!"
            hide a_talk
            jump cadangan_ch4_1

        "4 dan BELAJAR":
            hide screen soal_panel
            $ fase1_benar += 1
            $ quiz_score  += 1
            show screen feedback_screen("berhasil")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            k "4 kata! Dan kata[0].upper() = BELAJAR!"
            k "Sekarang RASAKAN INI!"
            hide k_angrytalk
            play sound "audio/sfx/chapter 4/monster.mp3"
            show dur_talk at Position(xalign=0.5, yalign=0.2), getar with dissolve
            dur "GUH!?! Tidak mungkin kau tahu itu...!"
            hide dur_talk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Bagus! split() menghasilkan 4 elemen, kata[0]='Belajar', .upper()='BELAJAR'!"
            a "Serangan pertama mengenai!"
            hide a_talk

        "4 dan Belajar":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Jumlah katanya benar 4, tapi .upper() mengubah ke HURUF KAPITAL SEMUA!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a ".upper() bukan .capitalize()! Hasilnya BELAJAR bukan Belajar!"
            hide a_talk
            jump cadangan_ch4_1

label cadangan_ch4_1:
    show screen soal_panel(
        nomor="1C",
        tema="Python – String Method",
        kode="teks = 'Digital Wayang Kreswara'\nkata = teks.split()\nprint(len(kata))\nprint(kata[2].upper())",
        pertanyaan="Apa output dari kode di atas?"
    )

    menu:
        "2 dan DIGITAL":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "2?! split() memecah PER SPASI—ada 3 kata di sana!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "'Digital Wayang Kreswara' punya 3 kata. Dan kata[2] itu yang KETIGA, bukan pertama!"
            hide a_talk
            jump cadangan_ch4_1

        "3 dan KRESWARA":
            hide screen soal_panel
            $ fase1_benar += 1
            $ quiz_score  += 1
            show screen feedback_screen("berhasil")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            k "3 kata! kata[2] = 'Kreswara', .upper() = 'KRESWARA'!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Tepat! Indeks dimulai dari 0, jadi kata[2] adalah elemen ketiga. Lanjut!"
            hide a_talk
            jump soal_ch4_2

        "3 dan DIGITAL":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Jumlah katanya benar 3, tapi kata[2] bukan kata PERTAMA!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Indeks list mulai dari 0: kata[0]='Digital', kata[1]='Wayang', kata[2]='Kreswara'!"
            hide a_talk
            jump cadangan_ch4_1

        "3 dan Kreswara":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Jumlah benar, kata yang benar, tapi .upper() harus KAPITAL SEMUA!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a ".upper() mengubah SEMUA huruf menjadi kapital, bukan hanya huruf pertama!"
            hide a_talk
            jump cadangan_ch4_1

label soal_ch4_2:
    show screen soal_panel(
        nomor="2",
        tema="Sejarah – Pasca-Reformasi",
        kode="",
        pertanyaan="Pemisahan Polri dari ABRI/TNI pada 1999\nbertujuan untuk..."
    )

    menu:
        "Menghemat anggaran negara dengan mengurangi jumlah personel militer":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Anggaran?! Bukan itu alasannya!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Ini soal fungsi, bukan anggaran. Coba soal cadangan dulu!"
            hide a_talk
            jump cadangan_ch4_2

        "Memisahkan fungsi pertahanan (TNI) dari keamanan dalam negeri (Polri) agar lebih profesional":
            hide screen soal_panel
            $ fase1_benar += 1
            $ quiz_score  += 1
            show screen feedback_screen("berhasil")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            k "TNI untuk pertahanan, Polri untuk keamanan dalam negeri!"
            k "Sejarah reformasi adalah senjataku—SERANG!"
            hide k_angrytalk
            play sound "audio/sfx/chapter 4/monster.mp3"
            show dur_talk at Position(xalign=0.5, yalign=0.2), getar with dissolve
            dur "NGHH! Kau... kau tahu sejarah itu?!"
            hide dur_talk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Tepat! Pemisahan ini adalah bagian reformasi agar masing-masing profesional!"
            a "Dua serangan mengenai. Duryodana mulai goyah!"
            hide a_talk

        "Mempersiapkan Polri menjadi pasukan penjaga perdamaian PBB":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "PBB?! Ini soal reformasi internal, bukan misi internasional!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Polri dipisahkan untuk keamanan dalam negeri, bukan misi luar negeri!"
            hide a_talk
            jump cadangan_ch4_2

        "Menjadikan Polri bertanggung jawab langsung kepada DPR":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Bukan DPR! Polri bertanggung jawab kepada Presiden!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Polri berada di bawah Presiden, bukan DPR. Coba soal cadangan!"
            hide a_talk
            jump cadangan_ch4_2

label cadangan_ch4_2:
    show screen soal_panel(
        nomor="2C",
        tema="Sejarah – Pasca-Reformasi",
        kode="",
        pertanyaan="Penghapusan Dwifungsi ABRI pada era Reformasi\nberarti militer..."
    )

    menu:
        "Dibubarkan dan digantikan oleh polisi nasional":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Dibubarkan?! Militer tidak dibubarkan—hanya perannya yang dipangkas!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "TNI masih ada, tapi tidak lagi bisa duduk di DPR atau jabatan sipil!"
            hide a_talk
            jump cadangan_ch4_2

        "Tidak lagi menjalankan peran sosial-politik dan fokus pada fungsi pertahanan":
            hide screen soal_panel
            $ fase1_benar += 1
            $ quiz_score  += 1
            show screen feedback_screen("berhasil")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            k "Benar! Dwifungsi ABRI dihapus—militer kembali ke fungsi pertahanan saja!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Tepat! Militer tidak lagi boleh masuk ranah politik sejak era Reformasi. Lanjut!"
            hide a_talk
            jump soal_ch4_3

        "Anggota TNI diperbolehkan mendirikan partai politik sendiri":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Justru sebaliknya! Penghapusan Dwifungsi berarti militer KELUAR dari politik!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Reformasi memisahkan militer dari ranah sipil-politik, bukan memberinya lebih banyak peran!"
            hide a_talk
            jump cadangan_ch4_2

        "Jabatan presiden tidak lagi bisa dijabat perwira militer aktif":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Itu bukan inti dari penghapusan Dwifungsi ABRI!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Inti Dwifungsi adalah peran ganda militer di DPR/MPR dan jabatan sipil, bukan soal presiden!"
            hide a_talk
            jump cadangan_ch4_2

label soal_ch4_3:
    show screen soal_panel(
        nomor="3",
        tema="Python – Fungsi & Kondisional",
        kode="def kategori(nilai):\n    if nilai >= 80:\n        return 'Baik'\n    elif nilai >= 60:\n        return 'Cukup'\n    __________:\n        return 'Kurang'\n\nprint(kategori(45))",
        pertanyaan="Isi __________ agar program mencetak 'Kurang'."
    )

    menu:
        "elif nilai < 60":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "elif bisa dipakai tapi kurang tepat di sini—lebih baik pakai else!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Kondisi terakhir yang menangkap semua pakai else saja. Coba lagi!"
            hide a_talk
            jump cadangan_ch4_3

        "if nilai < 60":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "if baru di sini?! Itu akan membuat blok kondisional baru yang tidak terhubung!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Tidak bisa pakai if lagi di sini karena sudah dalam rangkaian if-elif. Pakai else!"
            hide a_talk
            jump cadangan_ch4_3

        "else":
            hide screen soal_panel
            $ fase1_benar += 1
            $ quiz_score  += 1
            show screen feedback_screen("berhasil")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            k "ELSE! Blok terakhir tanpa kondisi—menangkap semua yang tersisa!"
            k "Nilai 45 tidak memenuhi >=80 maupun >=60, jadi jatuh ke else!"
            k "INI UNTUKMU, DURYODANA!!"
            hide k_angrytalk
            play sound "audio/sfx/chapter 4/monster.mp3"
            show dur_talk at Position(xalign=0.5, yalign=0.2), getar with dissolve
            dur "GRAAAAHHH Tiga kali?! TIDAK MUNGKIN!"
            hide dur_talk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Luar biasa, Wara. Fase 1 selesai. Duryodana mulai terhuyung!"
            hide a_talk

        "elif True":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "elif True secara teknis bisa, tapi cara yang benar dan bersih adalah else!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "else adalah cara yang tepat untuk menangkap semua kondisi yang tidak terpenuhi!"
            hide a_talk
            jump cadangan_ch4_3

    if fase1_benar >= 2:
        show k_angrytalk at Position(xalign=0.5, yalign=0.3) with dissolve
        k "Aku mulai memahami polamu, Duryodana."
        k "Setiap seranganmu yang angkuh... aku akan patahkan satu per satu."
        hide k_angrytalk

    jump boss_duryodana_fase2


label boss_duryodana_fase2:
    play music "game/audio/backsound/Chapter 1/fase 2.mp3" fadein 1.0
    hide screen state_roh_screen

    show effect_8 at truecenter with dissolve

    pause 3.0

    scene bg_istana_duryodana with dissolve

    nr "── FASE 2: RAGE STATE — Duryodana Mengamuk! ──"

    show dur_talk at Position(xalign=0.5, yalign=0.2), getar with dissolve
    dur "CUKUP!!"
    dur "CUKUP PERMAINANNYA!"
    dur "Kalau begitu aku tidak akan menahan diri lagi!"
    hide dur_talk

    show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
    a "Wara, hati-hati! Rage State aktif!"
    a "Serangannya akan semakin sulit sekarang!"
    hide a_talk

    show k_angrytalk at Position(xalign=0.5, yalign=0.3) with dissolve
    k "Semakin sulit?"
    k "Bagus kalau begitu. Aku juga tidak akan menahan diri."
    hide k_angrytalk

label cadangan_ch4_3:
    show screen soal_panel(
        nomor="3C",
        tema="Python – Fungsi & Kondisional",
        kode="def hitung(a, b):\n    return a + b\n\nhasil = hitung(10, 7)\nprint(hasil)",
        pertanyaan="Apa output dari kode di atas?"
    )

    menu:
        "3":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "3?! return a + b itu PENJUMLAHAN, bukan pengurangan!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Operator + berarti tambah. 10 + 7 = 17, bukan 10 - 7 = 3!"
            hide a_talk
            jump cadangan_ch4_3

        "17":
            hide screen soal_panel
            $ fase1_benar += 1
            $ quiz_score  += 1
            show screen feedback_screen("berhasil")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            k "17! hitung(10, 7) = 10 + 7 = 17. Fungsi return bekerja sempurna!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Tepat! Fungsi mengembalikan nilai hasil penjumlahan. Lanjut ke soal berikutnya!"
            hide a_talk
            jump soal_ch4_4

        "70":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "70?! Itu hasil perkalian 10 × 7, bukan penjumlahan!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Operatornya + (plus), bukan * (kali). 10 + 7 = 17!"
            hide a_talk
            jump cadangan_ch4_3

        "None":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "None muncul kalau fungsinya tidak ada return! Ini ada return a + b!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Fungsi yang tidak punya return memang menghasilkan None, tapi ini ada return!"
            hide a_talk
            jump cadangan_ch4_3


label soal_ch4_4:
    show screen soal_panel(
        nomor="4",
        tema="Sejarah – Pasca-Reformasi",
        kode="",
        pertanyaan="Pembentukan Mahkamah Konstitusi (MK) pada 2003\nmerupakan hasil Amandemen UUD 1945.\nSalah satu wewenang utama MK adalah..."
    )

    menu:
        "Mengadili presiden yang melakukan pelanggaran hukum pidana":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Presiden diadili?! Itu bukan wewenang MK!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "MK bukan untuk mengadili presiden secara pidana. Coba soal cadangan!"
            hide a_talk
            jump cadangan_ch4_4

        "Menguji undang-undang terhadap UUD 1945 dan memutus sengketa hasil pemilu":
            hide screen soal_panel
            $ fase2_benar += 1
            $ quiz_score  += 1
            show screen feedback_screen("berhasil")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            k "Judicial review dan sengketa pemilu—itulah wewenang MK!"
            k "Dan kamu, Duryodana—ini untuk wayang yang kau curi!"
            hide k_angrytalk
            play sound "audio/sfx/chapter 4/monster.mp3"
            show dur_talk at Position(xalign=0.5, yalign=0.2), getar with dissolve
            dur "GRAHHHH— Blind spot-ku...!"
            hide dur_talk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Tepat sasaran! Sejarah reformasi adalah senjatamu, Wara!"
            hide a_talk

        "Membentuk undang-undang bersama DPR":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Membentuk UU itu DPR dan Presiden, bukan MK!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "MK MENGUJI undang-undang, bukan membuat! Coba soal cadangan!"
            hide a_talk
            jump cadangan_ch4_4

        "Mengangkat dan memberhentikan hakim agung MA":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Hakim agung? Itu bukan wewenang MK, itu wewenang Komisi Yudisial!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "MK dan MA adalah lembaga berbeda! Coba soal cadangan!"
            hide a_talk
            jump cadangan_ch4_4

label cadangan_ch4_4:
    show screen soal_panel(
        nomor="4C",
        tema="Sejarah – Pasca-Reformasi",
        kode="",
        pertanyaan="Amandemen UUD 1945 (1999–2002) membatasi\nmasa jabatan presiden menjadi maksimal..."
    )

    menu:
        "1 periode (5 tahun)":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "1 periode saja?! Terlalu singkat—konstitusi memberi kesempatan dua kali!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "UUD hasil amandemen memberi hak presiden maksimal 2 periode, masing-masing 5 tahun!"
            hide a_talk
            jump cadangan_ch4_4

        "2 periode (masing-masing 5 tahun)":
            hide screen soal_panel
            $ fase2_benar += 1
            $ quiz_score  += 1
            show screen feedback_screen("berhasil")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            k "2 PERIODE, masing-masing 5 tahun! Tidak ada lagi presiden seumur hidup!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Tepat! Pembatasan ini adalah jantung dari amandemen—mencegah kekuasaan tanpa batas. Lanjut!"
            hide a_talk
            jump soal_ch4_5

        "3 periode (masing-masing 5 tahun)":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "3 periode?! Reformasi justru ingin memperketat batas kekuasaan!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Konstitusi menetapkan maksimal 2 periode saja, bukan 3!"
            hide a_talk
            jump cadangan_ch4_4

        "Tidak ada batasan periode":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Tidak ada batasan?! Itu sistem LAMA yang ingin diubah oleh Reformasi!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Amandemen justru dibuat UNTUK membatasi masa jabatan! Tidak ada batasan itu pra-reformasi!"
            hide a_talk
            jump cadangan_ch4_4

label soal_ch4_5:
    show screen soal_panel(
        nomor="5",
        tema="Python – Fungsi & List",
        kode="nilai = [60, 80, 90, 50, 70]\nhasil = []\nfor n in nilai:\n    if n >= 70:\n        hasil.append(n)\nprint(sum(hasil))\nprint(len(hasil))",
        pertanyaan="Apa output dari kode di atas?"
    )

    menu:
        "170 dan 2":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "170?! Kamu pakai n > 70 bukan n >= 70!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "n >= 70 artinya 70 JUGA masuk! [80, 90, 70], bukan [80, 90]!"
            hide a_talk
            jump cadangan_ch4_5

        "240 dan 3":
            hide screen soal_panel
            $ fase2_benar += 1
            $ quiz_score  += 1
            show screen feedback_screen("berhasil")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            k "240 dan 3! Nilai >=70 adalah [80,90,70]—sum=240, len=3!"
            k "Sekarang aku tidak akan beri kau waktu bernapas, Duryodana!"
            hide k_angrytalk
            play sound "audio/sfx/chapter 4/monster.mp3"
            show dur_talk at Position(xalign=0.5, yalign=0.2), getar with dissolve
            dur "NGGHH— MUSTAHIL! Kau benar-benar tahu semua ini?!"
            hide dur_talk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Fase 2 selesai! Duryodana tersudut. Satu fase lagi!"
            hide a_talk

        "350 dan 5":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "350?! Kamu mengambil semua elemen tanpa filter!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Ada filter n >= 70! Tidak semua nilai masuk ke hasil!"
            hide a_talk
            jump cadangan_ch4_5

        "170 dan 3":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Len-nya benar 3, tapi sumnya salah! Kamu lupa memasukkan 70!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "80+90+70=240, bukan 170! Angka 70 juga memenuhi >=70!"
            hide a_talk
            jump cadangan_ch4_5

    if fase2_benar >= 1:
        show k_angrytalk at Position(xalign=0.5, yalign=0.3) with dissolve
        k "Aku tidak punya waktu untuk lemah di sini."
        k "Wayang bapakku harus kembali. Ini pertarungan terakhir!"
        hide k_angrytalk

    jump boss_duryodana_fase3


label boss_duryodana_fase3_retry:
    $ fase3_benar   = 0
    hide screen timer_screen
    hide screen radar_roh_screen
    hide screen state_roh_screen
    hide screen soal_panel

    scene bg_istana_duryodana with dissolve

    show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
    a "Kita masih bisa, Wara. Duryodana sudah lemah—tinggal fase terakhir!"
    hide a_talk


label boss_duryodana_fase3:
    play music "game/audio/backsound/Chapter 1/fase 3.mp3" fadein 1.0
    hide screen state_roh_screen
    show screen state_roh_screen("marah")
    pause 1.0

    show effect_3 at truecenter with dissolve

    pause 3.0

    scene bg_istana_duryodana with dissolve

    nr "── FASE 3: ENRAGED MODE — Chaos Pressure! ──"

    show dur_talk at Position(xalign=0.5, yalign=0.2), getar with dissolve
    dur "TIDAK... TIDAK TIDAK TIDAK!"
    dur "KALAU BEGITU AKU AKAN MENGHANCURKAN SEMUANYA BERSAMAMU!"
    hide dur_talk

    show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
    a "Wara! Enraged Mode—ini yang paling berbahaya!"
    a "Tapi kita sudah sejauh ini. Jangan mundur sekarang!"
    a "-Jangan gegabah Wara."
    a "-Tenang, ada aku di sini."
    a "-Hati-hati Wara."
    hide a_talk

    show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
    k "Mundur?"
    k "Aku tidak datang ke sini untuk mundur."
    k "Ini pertarungan terakhir, Duryodana. Bersiaplah."
    hide k_angrytalk

label cadangan_ch4_5:
    show screen soal_panel(
        nomor="5C",
        tema="Python – Fungsi & List",
        kode="nilai = [60, 80, 90, 50, 70]\nhasil = [n for n in nilai if n > 70]\nprint(sum(hasil))\nprint(len(hasil))",
        pertanyaan="Apa output dari kode di atas?"
    )

    menu:
        "240 dan 3":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "240?! Perhatikan operatornya—ini n > 70, BUKAN n >= 70!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "n > 70 artinya 70 TIDAK masuk! Hanya [80, 90] yang lolos filter!"
            hide a_talk
            jump cadangan_ch4_5

        "170 dan 2":
            hide screen soal_panel
            $ fase2_benar += 1
            $ quiz_score  += 1
            show screen feedback_screen("berhasil")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            k "170 dan 2! n > 70 → hanya [80, 90]. sum=170, len=2. Operator > vs >= itu beda!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Tepat! > (lebih dari) tidak memasukkan 70 sendiri. Lanjut ke fase final!"
            hide a_talk
            jump soal_ch4_6

        "350 dan 5":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "350?! Kamu mengambil semua elemen tanpa filter sama sekali!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Ada filter n > 70! 60, 50, dan 70 tidak lolos. Hanya [80, 90]!"
            hide a_talk
            jump cadangan_ch4_5

        "170 dan 3":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Sumnya benar 170, tapi lennya salah! n > 70 tidak memasukkan 70!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "n > 70 → [80, 90] saja, len = 2 bukan 3. 70 tidak lolos karena operator >!"
            hide a_talk
            jump cadangan_ch4_5

label soal_ch4_6:
    show screen timer_screen(length=25.0)
    show screen soal_panel(
        nomor="6",
        tema="Python – String & List",
        kode="kalimat = 'Belajar Python Itu Seru'\nkata = kalimat.split()\nprint(len(kata))\nprint(kata[0].upper())",
        pertanyaan="Apa output dari kode di atas? (Fase Final)"
    )

    menu:
        "3 dan BELAJAR":
            hide screen timer_screen
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "AUGH— bukan 3! Aku tidak boleh salah di titik ini!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Hitung lagi katanya! Coba soal serupa!"
            hide a_talk
            jump cadangan_ch4_6

        "4 dan Belajar":
            hide screen timer_screen
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Jumlah benar, tapi .upper() membuat semua KAPITAL, bukan capitalize!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a ".upper() → BELAJAR bukan Belajar! Coba soal serupa!"
            hide a_talk
            jump cadangan_ch4_6

        "4 dan BELAJAR":
            hide screen timer_screen
            hide screen soal_panel
            $ fase3_benar += 1
            $ quiz_score  += 1
            show screen feedback_screen("berhasil")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            k "4 KATA DAN BELAJAR— split() membagi per spasi, kata[0].upper() = BELAJAR!"
            k "Sejarah dan kodeku tak bisa kau remukkan, Duryodana!"
            hide k_angrytalk
            play sound "audio/sfx/chapter 4/monster.mp3"
            show dur_talk at Position(xalign=0.5, yalign=0.2), getar with dissolve
            dur "GRAAAHHHH— Tidak mungkin... tidak... MUNGKIN!"
            hide dur_talk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Tepat! Satu pukulan lagi, Wara. Akhiri dia sekarang!"
            hide a_talk

        "3 dan belajar":
            hide screen timer_screen
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Salah dua-duanya lagi! Fokus Wara—kita hampir menang!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "4 kata dan BELAJAR (kapital semua)! Coba soal serupa!"
            hide a_talk
            jump cadangan_ch4_6

label cadangan_ch4_6:
    show screen timer_screen(length=25.0)
    show screen soal_panel(
        nomor="6C",
        tema="Python – String & List",
        kode="kalimat = 'Wayang Kulit Jawa'\nkata = kalimat.split()\nprint(len(kata))\nprint(kata[1].upper())",
        pertanyaan="Apa output dari kode di atas?"
    )

    menu:
        "2 dan WAYANG":
            hide screen timer_screen
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "2?! Ada 3 kata di kalimat itu! Dan kata[1] bukan kata pertama!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "'Wayang Kulit Jawa' = 3 kata. kata[1] = 'Kulit' (indeks mulai 0). Coba soal serupa!"
            hide a_talk
            jump cadangan_ch4_6b

        "3 dan KULIT":
            hide screen timer_screen
            hide screen soal_panel
            $ fase3_benar += 1
            $ quiz_score  += 1
            show screen feedback_screen("berhasil")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            k "3 KATA dan KULIT! split() → 3 elemen, kata[1]='Kulit', .upper()='KULIT'!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Tepat! Sekarang soal terakhir—kerahkan semua kekuatanmu, Wara!"
            hide a_talk
            jump soal_ch4_7

        "3 dan WAYANG":
            hide screen timer_screen
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Jumlah katanya benar 3, tapi kata[1] bukan kata pertama!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Indeks mulai dari 0: kata[0]='Wayang', kata[1]='Kulit', kata[2]='Jawa'! Coba lagi!"
            hide a_talk
            jump cadangan_ch4_6b

        "3 dan Kulit":
            hide screen timer_screen
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Kata yang dipilih benar, tapi .upper() harus KAPITAL SEMUA!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a ".upper() → KULIT (semua kapital), bukan Kulit (hanya huruf pertama)! Coba lagi!"
            hide a_talk
            jump cadangan_ch4_6b

label cadangan_ch4_6b:
    show screen timer_screen(length=25.0)
    show screen soal_panel(
        nomor="6C-2",
        tema="Sejarah – Pasca-Reformasi",
        kode="",
        pertanyaan="Pemilihan umum presiden secara langsung\noleh rakyat Indonesia pertama kali\ndilaksanakan pada tahun..."
    )

    menu:
        "1999":
            hide screen timer_screen
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "1999 ada pemilu legislatif, tapi presiden masih dipilih oleh MPR!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Pemilu langsung presiden baru dilaksanakan setelah amandemen UUD selesai!"
            hide a_talk
            jump cadangan_ch4_6b

        "2004":
            hide screen timer_screen
            hide screen soal_panel
            $ fase3_benar += 1
            $ quiz_score  += 1
            show screen feedback_screen("berhasil")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            k "2004! SBY terpilih dalam pemilu langsung pertama—buah nyata Reformasi!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Tepat! Amandemen UUD 1945 memungkinkan rakyat memilih langsung. Lanjut soal terakhir!"
            hide a_talk
            jump soal_ch4_7

        "2001":
            hide screen timer_screen
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "2001?! Itu tahun Megawati menggantikan Gus Dur lewat Sidang Istimewa MPR!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Pergantian presiden 2001 bukan lewat pemilu langsung. Pemilu langsung baru di 2004!"
            hide a_talk
            jump cadangan_ch4_6b

        "2009":
            hide screen timer_screen
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "2009 pemilu langsung yang KEDUA! Yang pertama sudah lebih dulu, 5 tahun sebelumnya!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "SBY pertama kali terpilih di 2004, bukan 2009. Itu periode keduanya!"
            hide a_talk
            jump cadangan_ch4_6b

label soal_ch4_7:
    show screen timer_screen(length=25.0)
    show screen soal_panel(
        nomor="7 – TERAKHIR",
        tema="Python – Fungsi & List Kombinasi",
        kode="nilai = [60, 80, 90, 50, 70]\nhasil = []\nfor n in nilai:\n    if n >= 70:\n        hasil.append(n)\nprint(sum(hasil))\nprint(len(hasil))",
        pertanyaan="Apa output dari kode di atas?"
    )

    menu:
        "170 dan 2":
            hide screen timer_screen
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "TIDAK— 70 juga memenuhi >= 70, bukan cuma 80 dan 90!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Ingat, >= artinya lebih dari ATAU SAMA DENGAN! 70 termasuk!"
            hide a_talk
            jump cadangan_ch4_7

        "240 dan 3":
            hide screen timer_screen
            hide screen soal_panel
            $ fase3_benar += 1
            $ quiz_score  += 1
            show screen feedback_screen("berhasil")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            k "[80,90,70] → sum=240, len=3!"
            k "INI SERANGANKU YANG TERAKHIR UNTUKMU, DURYODANA!!!"
            hide k_angrytalk
            play sound "audio/sfx/chapter 4/monster.mp3"
            jump boss_duryodana_menang

        "350 dan 5":
            hide screen timer_screen
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Semua elemen?! Ada filter n >= 70—tidak semua masuk!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "60 dan 50 tidak memenuhi >= 70! Hanya [80,90,70] yang masuk!"
            hide a_talk
            jump cadangan_ch4_7

        "240 dan 4":
            hide screen timer_screen
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Sum benar 240 tapi len salah! Hitung lagi elemen yang >= 70!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "[80,90,70]—hanya 3 elemen, bukan 4! 60 dan 50 tidak masuk!"
            hide a_talk
            jump cadangan_ch4_7

label cadangan_ch4_7:
    show screen timer_screen(length=25.0)
    show screen soal_panel(
        nomor="7C",
        tema="Python – Fungsi & List",
        kode="nilai = [60, 80, 90, 50, 70]\nhasil = [n for n in nilai if n >= 80]\nprint(sum(hasil))\nprint(len(hasil))",
        pertanyaan="Apa output dari kode di atas?"
    )

    menu:
        "240 dan 3":
            hide screen timer_screen
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "240?! Filternya n >= 80—70 tidak masuk karena 70 < 80!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "n >= 80 → hanya [80, 90]. sum=170, len=2. Beda tipis dengan >= 70! Coba soal serupa!"
            hide a_talk
            jump cadangan_ch4_7b

        "170 dan 2":
            hide screen timer_screen
            hide screen soal_panel
            $ fase3_benar += 1
            $ quiz_score  += 1
            show screen feedback_screen("berhasil")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            k "170 dan 2! n >= 80 → [80, 90]. sum=170, len=2. HABISI DIA SEKARANG!"
            hide k_angrytalk
            play sound "audio/sfx/chapter 4/monster.mp3"
            show dur_talk at Position(xalign=0.5, yalign=0.2), getar with dissolve
            dur "TIDAK MUNGKIN... KAU BISA MEMECAHKAN SEMUANYA?!"
            hide dur_talk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "SELESAI! Duryodana tidak bisa bertahan lagi!"
            hide a_talk
            jump boss_duryodana_menang

        "350 dan 5":
            hide screen timer_screen
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "350?! Kamu mengambil semua tanpa filter! Ada kondisi n >= 80!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Hanya nilai >= 80 yang masuk ke hasil! 60, 50, dan 70 tidak lolos! Coba soal serupa!"
            hide a_talk
            jump cadangan_ch4_7b

        "170 dan 3":
            hide screen timer_screen
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Sum benar 170 tapi len salah! n >= 80 → hanya [80, 90], bukan tiga elemen!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "70 tidak memenuhi >= 80! Jadi hanya 2 elemen yang masuk, bukan 3! Coba soal serupa!"
            hide a_talk
            jump cadangan_ch4_7b

label cadangan_ch4_7b:
    show screen timer_screen(length=25.0)
    show screen soal_panel(
        nomor="7C-2",
        tema="Sejarah – Pasca-Reformasi",
        kode="",
        pertanyaan="Komisi Pemberantasan Korupsi (KPK) dibentuk\npada era Pasca-Reformasi berdasarkan..."
    )

    menu:
        "Keputusan Presiden Soekarno tahun 1960":
            hide screen timer_screen
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Soekarno?! KPK lahir jauh setelah era Orde Lama!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "KPK adalah produk Reformasi—bukan era Soekarno. Pikirkan lagi!"
            hide a_talk
            jump cadangan_ch4_7b

        "Undang-Undang Nomor 30 Tahun 2002":
            hide screen timer_screen
            hide screen soal_panel
            $ fase3_benar += 1
            $ quiz_score  += 1
            show screen feedback_screen("berhasil")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            k "UU No.30 Tahun 2002! KPK lahir dari tuntutan Reformasi untuk berantas korupsi!"
            hide k_angrytalk
            play sound "audio/sfx/chapter 4/monster.mp3"
            show dur_talk at Position(xalign=0.5, yalign=0.2), getar with dissolve
            dur "TIDAK MUNGKIN... KAU BISA MEMECAHKAN SEMUANYA?!"
            hide dur_talk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "SELESAI! Duryodana tidak bisa bertahan lagi—kemenangan ada di tanganmu, Wara!"
            hide a_talk
            jump boss_duryodana_menang

        "Peraturan Pemerintah Soeharto tahun 1985":
            hide screen timer_screen
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Era Soeharto?! KPK justru dibentuk KARENA warisan korupsi Orde Baru!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "KPK lahir dari gerakan Reformasi pasca-1998 sebagai reaksi atas korupsi Orde Baru!"
            hide a_talk
            jump cadangan_ch4_7b

        "Dekrit Presiden Habibie tahun 1998":
            hide screen timer_screen
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Habibie memang era Reformasi, tapi KPK baru resmi terbentuk 4 tahun setelahnya!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "KPK dibentuk oleh UU No.30 Tahun 2002—di era Presiden Megawati, bukan Habibie!"
            hide a_talk
            jump cadangan_ch4_7b

label boss_duryodana_menang:
    hide screen radar_roh_screen
    hide screen timer_screen
    stop music fadeout 0.5

    scene bg_menang_dur with dissolve
    play sound "audio/sfx/chapter 4/gelombang energi.mp3"
    play music "audio/backsound/Chapter 4/duryodana_kalah.mp3" fadein 1.0

    k "SELESAIKAN!!"

    show dur_talk at Position(xalign=0.5, yalign=0.2), getar with dissolve
    dur "AGHHH!!! tidak... MUNGKIN!"
    dur "AKU... DURYODANA..."
    dur "TIDAK MUNGKIN KALAH!!!"
    hide dur_talk

    show effect_3 at truecenter with dissolve

    pause 3.0

    stop music fadeout 1.0
    play music "audio/backsound/Chapter 1/vanguardiacreate-the-final-countdown-250335 (1).mp3" fadein 2.0

    scene bg_langit_jingga_virtual with dissolve

    nr "Akhirnya, kekalahan Duryodana pun tiba."
    nr "Saat Kreswara mulai memahami pola serangannya yang angkuh dan penuh kesombongan,"
    nr "dia menyadari bahwa Duryodana terlalu percaya diri bahwa segalanya bisa diperintah sesuka hati."
    nr "Sementara itu, Kreswara selalu membengkokkan perintah-perintah yang tidak masuk akal baginya."

    nr "Kekalahan Duryodana dibumbui oleh teriakannya yang menggema,"
    nr "sementara langit perlahan berubah cerah dengan warna jingga yang terasa lebih megah dari apapun."
    nr "Layaknya saat Wara disambut suara ibunya untuk pulang."
    nr "Layaknya mimpi-mimpinya yang terus ditenggelamkan."
    nr "Layaknya dirinya sendiri yang tak pernah menyerah, apapun yang terjadi."


    show k_smile at Position(xalign=0.5, yalign=0.3) with dissolve
    k "(Memandang langit sore virtual, meresapi hangatnya)"
    hide k_smile

    nr "Perlahan-lahan, beberapa rumah dan bangunan mulai menghapus dirinya sendiri"
    nr "layaknya program yang akan ditutup."
    nr "Melihat hal itu, pikiran Kreswara langsung tertuju pada AS-LEEN."

    nr "Saat Kreswara baru saja berbalik, tiba-tiba AS-LEEN langsung memeluk tubuhnya,"
    nr "sementara tubuh gadis itu perlahan-lahan mulai terhapus juga."

    show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
    a "Semua pengetahuan yang kumiliki selama ini sebagai AI canggih"
    a "pada akhirnya tidak berguna untuk melawan takdir perpisahan."
    a "Memang memalukan."
    a "Namun, aku tetap berterima kasih atas kesempatan yang telah kamu berikan selama ini."
    a "Sebuah kesempatan untuk melihat seluruh keindahan tentang bagaimana rasanya menjadi manusia melalui dirimu."
    a "Sesuatu yang sebelumnya tidak pernah bisa kurasakan."
    a "Sebuah kesempatan yang bahkan tidak dapat dirasakan oleh AI mana pun di dunia ini."
    a "Aku, AS-LEEN, sangat bahagia bisa merasakan dan melihat semua itu."
    hide a_talk

    show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
    a "Dan aku yakin kamu bisa menggapai mimpimu."
    a "Kamu bisa melakukan hal-hal besar, hal-hal baik yang besar."
    a "Aku mengatakan ini bukan sebagai AI yang mengetahui segalanya,"
    a "melainkan sebagai seseorang yang paling dekat denganmu."
    a "Seseorang yang paling kamu ingat. Seseorang yang paling berarti bagimu,"
    a "bukan?\""
    hide a_talk

    show k_smile at Position(xalign=0.5, yalign=0.3) with dissolve
    k "Aku juga berterima kasih."
    k "Dan aku berjanji, meskipun akhir seperti apapun menghampiri kita nanti,"
    k "aku akan mengabadikan dirimu selama kakiku masih menginjak bumi ini."
    k "Kisah kita akan terus abadi dan hidup, baik dalam bentuk apapun yang akan kubuat nanti"
    k "maupun dalam hati orang-orang yang mengetahui kisah kita."
    hide k_smile

    stop music