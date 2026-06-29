################################################################################
## Inisialisasi
################################################################################

init offset = -1


################################################################################
## Gaya
################################################################################

style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")


style button:
    properties gui.button_properties("button")

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5


style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")


style bar:
    ysize gui.bar_size
    left_bar Frame("gui/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    xsize gui.bar_size
    top_bar Frame("gui/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    ysize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    xsize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    ysize gui.slider_size
    base_bar Frame("gui/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/slider/horizontal_[prefix_]thumb.png"

style vslider:
    xsize gui.slider_size
    base_bar Frame("gui/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/slider/vertical_[prefix_]thumb.png"


style frame:
    padding gui.frame_borders.padding
    background Frame("gui/frame.png", gui.frame_borders, tile=gui.frame_tile)



################################################################################
## Layar In-game
################################################################################


## Layar Say ###################################################################
##
## Layar say di gunakan untuk menampilkan dialog kepada pemain. Ini menggunakan
## dua parameter, who dan what, yang merupakan nama karakter yang berbicara dan
## text yang akan di tampilkan, masing-masing. (Kedua parameter dapat berisi
## None jika tidak ada nama yang di berikan.
##
## Layar ini harus membuat text yang dapat di tampilkan dengan id "what", yang
## di mana Ren'Py menggunakan ini untuk mengatur tampilan text. Ini juga dapat
## membuat sesuatu yang dapat di tampilkan dengan id "who" dan id "window" untuk
## mengaplikasikan properti gaya.
##
## https://www.renpy.org/doc/html/screen_special.html#say

screen say(who, what):

    window:
        id "window"

        if who is not None:

            window:
                id "namebox"
                style "namebox"
                text who id "who"

        text what id "what"


    ## Jika ada gambar di sisi, tampilkan di atas text. Jangan tampilkan di
    ## versi HP[Handphone)(Android) - Karena tidak ada ruang.
    if not renpy.variant("small"):
        add SideImage() xalign 0.0 yalign 1.0


## Buat namebox tersedia untuk mengatur gaya melalui objek karakter.
init python:
    config.character_id_prefixes.append('namebox')

style window is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue

style namebox is default
style namebox_label is say_label


style window:
    xalign 0.5
    yoffset -16
    xfill True
    yalign gui.textbox_yalign
    ysize gui.textbox_height
    
    background Transform("gui/textboxx.png", size=(800, 160), xalign=0.5, yalign=1.0)  # Sesuaikan ukuran

style window:
    variant "small"

    xfill False
    xsize 700

    xalign 0.41
    yalign 0.9

    ysize 120

    background "gui/textboxx.png"

style namebox:
    xpos gui.name_xpos
    xanchor gui.name_xalign
    xsize gui.namebox_width
    yoffset -20
    ypos gui.name_ypos
    ysize gui.namebox_height
    padding gui.namebox_borders.padding
    background Frame("gui/namebox.png", gui.namebox_borders, tile=gui.namebox_tile, xalign=gui.name_xalign)

style namebox:
    variant "small"
    yoffset -45

style say_label:
    properties gui.text_properties("name", accent=True)
    xalign gui.name_xalign
    xoffset 30
    yoffset 1
    yalign 0.5
    minwidth 100
    size 32

style say_dialogue:
    properties gui.text_properties("dialogue")

    xpos gui.dialogue_xpos
    xsize gui.dialogue_width
    ypos gui.dialogue_ypos

    adjust_spacing False

## Layar masukkan/input ########################################################
##
## Layar ini di gunakan untuk menampilkan renpy.input. Parameter prompt
## digunakan untuk meneruskan text yang di prompt/minta.
##
## Layar ini harus membuat input yang dapat di tampilkan dengan id "input" untuk
## menerima berbagai parameter masukan.
##
## https://www.renpy.org/doc/html/screen_special.html#input

screen input(prompt):
    style_prefix "input"

    window:

        vbox:
            xanchor gui.dialogue_text_xalign
            xpos gui.dialogue_xpos
            xsize gui.dialogue_width
            ypos gui.dialogue_ypos

            text prompt style "input_prompt"
            input id "input"

style input_prompt is default

style input_prompt:
    xalign gui.dialogue_text_xalign
    properties gui.text_properties("input_prompt")

style input:
    xalign gui.dialogue_text_xalign
    xmaximum gui.dialogue_width


## Layar Pilihan ###############################################################
##
## Layar ini digunakan untuk menampilkan pilihan dalam game yang disajikan oleh
## menu statement. Satu parameter, item, adalah daftar objek, masing-masing
## dengan bidang keterangan dan tindakan.
##
## https://www.renpy.org/doc/html/screen_special.html#choice

screen choice(items):
    modal True
    style_prefix "choice"

    # Hentikan sfx mengetik ketika menu pilihan ditampilkan
    on "show" action Stop("typing")
    on "replace" action Stop("typing")

    vbox:
        xpos 0.50  # Posisi x di 50% layar
        yalign 0.5
        spacing 20


        for i in items:
            button:
                hovered Play("sound", "audio/hover.ogg")
                action i.action
                xsize 400  # Lebar tombol
                ysize 60   # Tinggi tombol
                background Frame("gui/button_choice_idle.png")

                # Teks pilihan, ditampilkan di atas background
                text i.caption:
                    xalign 0.5
                    yalign 0.5
                    xsize 710
                    color "#312E4B"          # Warna teks normal
                    hover_color "#c4676e"    # Warna teks saat di-hover (jika diperlukan)
                    size 20
                    textalign 0.5
                    line_spacing 5


style choice_vbox is vbox
style choice_button is button
style choice_button_text is button_text

style choice_vbox:
    xalign 0.5
    ypos 270
    yanchor 0.5

    spacing gui.choice_spacing

style choice_button is default:
    properties gui.button_properties("choice_button")

style choice_button_text is default:
    properties gui.text_properties("choice_button")



## Layar Menu Cepat/Quick Menu #################################################
##
## Menu cepat ditampilkan dalam game untuk memudahkan akses ke menu di luar
## game.
screen quick_menu():

    ## Memastikan ini muncul di atas layar yang lain.
    zorder 100

    # TAMBAHKAN KONDISI INI
    if quick_menu and not renpy.get_screen("choice"):
        # Quick menu hanya tampil jika tidak ada menu choice

        hbox:
            style_prefix "quick"
            style "quick_menu"

            # textbutton _("Kembali") action Rollback()
            imagebutton:
                xoffset (-400 if renpy.variant("small") else -330)
                yoffset -130
                idle im.Scale("images/btn_light_history_idle.png", 40, 40)
                hover im.Scale("images/btn_light_history_hover.png", 40, 40)
                action ShowMenu('history')        

            imagebutton:
                yoffset -80
                xoffset (460 if renpy.variant("small") else 490)
                idle im.Scale("images/btn_light_skip_idle.png", 40, 40)
                hover im.Scale("images/btn_light_skip_hover.png", 40, 40)
                action Skip()  
                alternate Skip(fast=True, confirm=True)

            imagebutton:
                yoffset -130
                xoffset (410 if renpy.variant("small") else 450)
                idle im.Scale("images/btn_light_continue_idle.png", 40, 40)
                hover im.Scale("images/btn_light_continue_hover.png", 40, 40)
                action Preference("auto-forward", "toggle")

            imagebutton:
                yoffset -30
                xoffset (360 if renpy.variant("small") else 410)
                idle im.Scale("images/btn_light_save_idle.png", 40, 40)
                hover im.Scale("images/btn_light_save_hover.png", 40, 40)
                action ShowMenu('save')

            # textbutton _("Simpan.C") action QuickSave()
            
            imagebutton:
                xoffset (-450 if renpy.variant("small") else -490)
                yoffset -80
                idle im.Scale("images/btn_light_load_idle.png", 40, 40)
                hover im.Scale("images/btn_light_load_hover.png", 40, 40)
                action QuickLoad()

            imagebutton:
                yoffset -30
                xoffset (-500 if renpy.variant("small") else -530)
                idle im.Scale("images/btn_light_options_idle.png", 40, 40)
                hover im.Scale("images/btn_light_options_hover.png", 40, 40)
                action ShowMenu('preferences')


## Kode ini memastikan layar quick_menu di tampilkan di dalam permainan,
## kapanpun player tidak secara langsung menyembunyikan antarmuka.
init python:
    config.overlay_screens.append("quick_menu")

default quick_menu = True

style quick_menu is hbox
style quick_button is default
style quick_button_text is button_text

style quick_menu:
    xalign 0.5
    yalign 1.0

style quick_button:
    properties gui.button_properties("quick_button")

style quick_button_text:
    properties gui.text_properties("quick_button")
################################################################################
## Layar Menu Utama dan Menu Permainan
################################################################################

## Layar navigasi ##############################################################
##
## Layar ini di ikutsertakan di menu utama dan permainan, dan menyediakan
## navigasi ke menu lainnya, dan untuk memulai permainan.

screen navigation():

    vbox:
        style_prefix "navigation"

        xpos gui.navigation_xpos
        yalign 0.5
        

        spacing gui.navigation_spacing

        if main_menu:

            textbutton _("Mulai") action Start()

        else:

            textbutton _("Riwayat") action ShowMenu("history")

            textbutton _("Simpan") action ShowMenu("save")

        textbutton _("Muat") action ShowMenu("load")

        textbutton _("Setting") action ShowMenu("preferences")

        if _in_replay:

            textbutton _("Akhiri Replay") action EndReplay(confirm=True)

        elif not main_menu:

            textbutton _("Menu Utama") action MainMenu()

        textbutton _("Tentang") action ShowMenu("about")

        if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):

            ## Bantuan tidak perlu atau relevan dengan perangkat mobile.
            textbutton _("Bantuan") action ShowMenu("help")

        if renpy.variant("pc"):

            ## Tombol keluar dilarang di iOS dan tidak diperlukan di Android dan
            ## Web.
            textbutton _("Keluar") action Quit(confirm=not main_menu)


style navigation_button is gui_button
style navigation_button_text is gui_button_text

style navigation_button:
    size_group "navigation"
    properties gui.button_properties("navigation_button")

style navigation_button_text:
    properties gui.text_properties("navigation_button")


## Layar Menu utama ############################################################
##
## Digunakan untuk menampilkan menu utama ketika Ren'Py dimulai.
##
## https://www.renpy.org/doc/html/screen_special.html#main-menu

screen main_menu():

    ## Ini Memastikan Layar Menu Yang Lain Telah Di Timpa
    tag menu

    add gui.main_menu_background
    

    vbox:
        xpos 70
        ypos 170
        spacing 15

        imagebutton:
            idle "images/button start.png"
            hover "images/hover start.png"
            action ShowMenu("chapter_select")
            hovered Play("sound", "audio/hover.ogg")
            at Transform(zoom=0.2)

        imagebutton:
            idle "images/button load.png"
            hover "images/hover load.png"
            action ShowMenu("load")
            hovered Play("sound", "audio/hover.ogg")
            at Transform(zoom=0.2)

        imagebutton:
            idle "images/button setting.png"
            hover "images/hover setting.png"
            action ShowMenu("preferences")
            hovered Play("sound", "audio/hover.ogg")
            at Transform(zoom=0.2)

        imagebutton:
            idle "images/button about.png"
            hover "images/hover about.png"
            action ShowMenu("about")
            hovered Play("sound", "audio/hover.ogg")
            at Transform(zoom=0.2)

        imagebutton:
            idle "images/button quit.png"
            hover "images/hover quit.png"
            action Quit(confirm=True)
            hovered Play("sound", "audio/hover.ogg")
            at Transform(zoom=0.2)


    ## Frame kosong ini menggelap di menu utama.
    frame:
        style "main_menu_frame"

    ## Pernyataan 'use' mengikutsertakan layar lain ke layar ini. Isi sebenarnya
    ## dari menu utama adalah layar navigasi.
    # use navigation

    if gui.show_name:

        vbox:
            style "main_menu_vbox"

            text "[config.name!t]":
                style "main_menu_title"

            text "[config.version]":
                style "main_menu_version"


style main_menu_frame is empty
style main_menu_vbox is vbox
style main_menu_text is gui_text
style main_menu_title is main_menu_text
style main_menu_version is main_menu_text

style main_menu_frame:
    xsize 280
    yfill True

    

style main_menu_vbox:
    xalign 1.0
    xoffset -20
    xmaximum 800
    yalign 1.0
    yoffset -20

style main_menu_text:
    properties gui.text_properties("main_menu", accent=True)

style main_menu_title:
    properties gui.text_properties("title")

style main_menu_version:
    properties gui.text_properties("version")


## layar Menu Permainan ########################################################
##
## Ini menjalaskan struktur dasar yang paling sering di gunakan di layar menu
## permainan, ini ditampilkan beserta layar judul, dan menampilkan latar
## belakang,judul,dan navigasi.
##
## Parameter scroll dapat berisi 'None', atau "viewport" dan "vpgrid". Layar
## ini di maksudkan untuk di gunakan dengan cabang satu atau lebih, yang di
## tempatkan di dalamnya.

screen game_menu(title, scroll=None, yinitial=0.0, spacing=0):

    tag menu
    style_prefix "game_menu"

    add gui.game_menu_background

    # Panel putih transparan tengah
    frame:
        xpos 190
        ypos 0
        xsize 850
        ysize 720
        background Solid("#ffffffcc")

    # Sidebar button custom kiri
    vbox:
        xpos 70
        ypos 170
        spacing 15

        imagebutton:
            idle "images/button start.png"
            hover "images/hover start.png"
            action ShowMenu("chapter_select")
            hovered Play("sound", "audio/hover.ogg")
            at Transform(zoom=0.2)

        imagebutton:
            idle "images/button load.png"
            hover "images/hover load.png"
            selected_idle "images/active load.png"    # gambar saat aktif
            selected_hover "images/active load.png"
            selected renpy.get_screen("load")         # True kalau menu load sedang terbuka
            action ShowMenu("load")
            hovered Play("sound", "audio/hover.ogg")
            at Transform(zoom=0.2)

        imagebutton:
            idle "images/button setting.png"
            hover "images/hover setting.png"
            selected_idle "images/active setting.png"
            selected_hover "images/active setting.png"
            selected renpy.get_screen("preferences")
            action ShowMenu("preferences")
            hovered Play("sound", "audio/hover.ogg")
            at Transform(zoom=0.2)

        imagebutton:
            idle "images/button about.png"
            hover "images/hover about.png"
            selected_idle "images/active about.png"
            selected_hover "images/active about.png"
            selected renpy.get_screen("about")
            action ShowMenu("about")
            hovered Play("sound", "audio/hover.ogg")
            at Transform(zoom=0.2)

        imagebutton:
            idle "images/button quit.png"
            hover "images/hover quit.png"
            action Quit(confirm=True)
            hovered Play("sound", "audio/hover.ogg")
            at Transform(zoom=0.2)

    # Konten menu: load, setting, about, dll
    frame:
        xpos 220
        ypos 80
        xsize 760
        ysize 600
        background None

        if scroll == "viewport":

            viewport:
                yinitial yinitial
                scrollbars "vertical"
                mousewheel True
                draggable True
                pagekeys True

                vbox:
                    spacing spacing
                    transclude

        elif scroll == "vpgrid":

            vpgrid:
                cols 1
                yinitial yinitial
                scrollbars "vertical"
                mousewheel True
                draggable True
                pagekeys True
                spacing spacing
                transclude

        else:

            transclude

    # Judul menu
    text title:
        xpos 230
        ypos 55
        size 42
        color "#312E4B"

    # Tombol Riwayat
    imagebutton:
        idle "images/button history.png"
        hover "images/hover history.png"
        action ShowMenu('history')
        hovered Play("sound", "audio/hover.ogg")
        at Transform(zoom=0.2)
        xpos 70
        ypos 600

    # Tombol kembali
    imagebutton:
        idle "images/button back.png"
        hover "images/hover back.png"
        action Return()
        hovered Play("sound", "audio/hover.ogg")
        at Transform(zoom=0.2)
        xpos 70
        ypos 650

    
        



style game_menu_outer_frame is empty
style game_menu_navigation_frame is empty
style game_menu_content_frame is empty
style game_menu_viewport is gui_viewport
style game_menu_side is gui_side
style game_menu_scrollbar is gui_vscrollbar

style game_menu_label is gui_label
style game_menu_label_text is gui_label_text

style return_button is navigation_button
style return_button_text is navigation_button_text

style game_menu_outer_frame:
    bottom_padding 30
    top_padding 120

    background None

style game_menu_navigation_frame:
    xsize 280
    yfill True

style game_menu_content_frame:
    left_margin 40
    right_margin 20
    top_margin 5

style game_menu_viewport:
    xsize 920

style game_menu_vscrollbar:
    unscrollable gui.unscrollable

style game_menu_side:
    spacing 5

style game_menu_label:
    xpos 50
    ysize 120

style game_menu_label_text:
    size 50
    color gui.accent_color
    yalign 0.5

style return_button:
    xpos gui.navigation_xpos
    yalign 1.0
    yoffset -30


## Layar About #################################################################
##
## Layar ini menampilkan credit dan informasi copyright tentang game dan Ren.Py.
##
## Tidak ada yang spesial dengan layar ini, semenjak ini juga berperan sebagai
## contoh bagaimana membuat layar custom.

screen about():

    tag menu

    use game_menu(_("About"), scroll="viewport"):

        style_prefix "about"

        vbox:
            xpos 30
            ypos 60
            xsize 800  # batasi lebar supaya tidak melebar ke kanan
            spacing 5

            label "[config.name!t]"
            text _("Versi [config.version!t]\n")

            if gui.about:
                text "[gui.about!t]\n"

            text _("Dibuat Dengan {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only].\n\n[renpy.license!t]")


style about_label is gui_label
style about_label_text is gui_label_text:
    size gui.label_text_size
    color "#312e4b"

style about_text is gui_text:
    color "#312e4b"
    size 16
    xsize 800     # batasi lebar teks
    layout "subtitle"  # biar word wrap rapi


## Layar Load and Save #########################################################
##
## Layar ini bertanggungjawab untuk mengijinkan pemain menyimpan dan
## meload lagi. Semenjak mereke hampir memiliki hal yang sama, keduanya di
## implementasinan di percabangan layar ketiga, file_slots.
##
## https://www.renpy.org/doc/html/screen_special.html#save https://
## www.renpy.org/doc/html/screen_special.html#load

screen save():

    tag menu

    use file_slots(_("Simpan"))


screen load():

    tag menu

    use file_slots(_("Load"))


screen file_slots(title):

    default page_name_value = FilePageNameInputValue(
        pattern=_("Halaman {}"),
        auto=_("Otomatis save"),
        quick=_("Save cepat")
    )

    use game_menu(title):

        fixed:

            order_reverse True

            button:
                style "page_label"
                key_events True
                xalign 0.5
                yalign 0.2
                action page_name_value.Toggle()

                input:
                    style "page_label_text"
                    value page_name_value

            grid gui.file_slot_cols gui.file_slot_rows:
                style_prefix "slot"

                xalign 0.5
                yalign 0.7

                xspacing 20
                yspacing 20

                for i in range(gui.file_slot_cols * gui.file_slot_rows):

                    $ slot = i + 1

                    button:
                        action FileAction(slot)
                        style "slot_button"

                        has vbox

                        xalign 0.5
                        yalign 0.1
                        spacing 8

                        add FileScreenshot(slot):
                            xalign 0.5
                            xsize config.thumbnail_width
                            ysize config.thumbnail_height

                        text FileTime(slot, format=_("{#file_time}%A, %B %d %Y, %H:%M"), empty=_("Slot Kosong")):
                            style "slot_time_text"
                            xalign 0.5

                        text FileSaveName(slot):
                            style "slot_name_text"
                            xalign 0.5

                        key "save_delete" action FileDelete(slot)

            vbox:
                style_prefix "page"

                xalign 0.5
                yalign 1.0

                hbox:
                    xalign 0.5
                    spacing 5
                   

                    textbutton _("<") action FilePagePrevious()
                    key "save_page_prev" action FilePagePrevious()

                    if config.has_autosave:
                        textbutton _("{#auto_page}O") action FilePage("auto")

                    if config.has_quicksave:
                        textbutton _("{#quick_page}C") action FilePage("quick")

                    for page in range(1, 5):
                        textbutton "[page]" action FilePage(page)

                    textbutton _(">") action FilePageNext()
                    key "save_page_next" action FilePageNext()

                # if config.has_sync:
                #     if CurrentScreenName() == "save":
                #         textbutton _("Sinkronisasi Unggah"):
                #             action UploadSync()
                #             xalign 0.5
                #     else:
                #         textbutton _("Unduh Sinkronisasi"):
                #             action DownloadSync()
                #             xalign 0.5


style page_label is gui_label
style page_label_text is gui_label_text
style page_button:
    background im.Scale("images/page_normal.png", 30, 30)
    hover_background im.Scale("images/page_normal.png", 30, 30)
    selected_background im.Scale("images/page_active.png", 30, 30)
    insensitive_background im.Scale("images/page_normal.png", 30, 30)
    xminimum 30
    xmaximum 30
    yminimum 30
    ymaximum 30
    padding (0, 0, 0, 0)

style page_button_text:
    color "#3f356b"
    hover_color "#3f356b"
    selected_color "#ffffff"
    insensitive_color "#aaaaaa"
    size 18
    xalign 0.5
    yalign 0.5

style slot_button:
    xsize gui.slot_button_width
    ysize gui.slot_button_height
    background Frame("images/slot_load.png", 0, 0)
    hover_background Frame("images/slot_hover.png", 0, 0)
    padding (5, 5)

style slot_button_text:
    color "#333333"
    hover_color "#ffffff"
    size 14
    textalign 0.5

style slot_time_text is slot_button_text
style slot_name_text is slot_button_text

style page_label:
    xpadding 50
    ypadding 3
    xalign 0.5

style page_label_text:
    textalign 0.5
    layout "subtitle"
    hover_color gui.hover_color






## Layar preferensi/opsi #######################################################
##
## Layar preferensi mengijinkan pemain untuk mengkonfigurasi permainan untuk
## menyesuaikan gaya bermain masing masing individu.
##
## https://www.renpy.org/doc/html/screen_special.html#preferences

screen preferences():

    tag menu

    use game_menu(_("Setting"), scroll="viewport"):

        vbox:
            xpos 30
            ypos 60
            spacing 40

            ## BARIS 1 - DISPLAY + SKIP
            hbox:
                spacing 40
                

                if renpy.variant("pc") or renpy.variant("web"):
                    vbox:
                        style_prefix "radio"
                        xsize 200
                        spacing 5
                        label _("Tampilan")
                        textbutton _("Jendela") action Preference("display", "window")
                        textbutton _("Layar Penuh") action Preference("display", "fullscreen")

                vbox:
                    style_prefix "check"
                    xsize 200
                    spacing 5
                    label _("Lompati")
                    textbutton _("Belum Terlihat") action Preference("skip", "toggle")
                    textbutton _("Setelah Pilihan") action Preference("after choices", "toggle")
                    textbutton _("Transisi") action InvertSelected(Preference("transitions", "toggle"))

            ## BARIS 2 - SLIDER KIRI + KANAN
            hbox:
                spacing 40

                vbox:
                    style_prefix "slider"
                    xsize 280
                    spacing 5
                    label _("Kecepatan Text")
                    bar value Preference("text speed")
                    label _("Waktu Otomatis-Maju")
                    bar value Preference("auto-forward time")

                vbox:
                    style_prefix "slider"
                    xsize 280
                    spacing 5

                    if config.has_music:
                        label _("Volume Musik")
                        bar value Preference("music volume")

                    if config.has_sound:
                        label _("Volume Suara")
                        hbox:
                            bar value Preference("sound volume")
                            if config.sample_sound:
                                textbutton _("Tes") action Play("sound", config.sample_sound)

                    if config.has_voice:
                        label _("Volume Vokal")
                        hbox:
                            bar value Preference("voice volume")
                            if config.sample_voice:
                                textbutton _("Tes") action Play("voice", config.sample_voice)

                    null height 5
                    textbutton _("Senyapkan Semua"):
                        action Preference("all mute", "toggle")
                        style "mute_all_button"


style pref_label:
    top_margin gui.pref_spacing
    bottom_margin 2

style pref_label_text:
    yalign 1.0
    color "#312e4b"
    size 20
    outlines []
    font "fonts/BarlowCondensed-SemiBoldItalic.ttf"

style pref_vbox:
    xsize 225
    spacing 8

## Radio
style radio_label is pref_label
style radio_label_text is pref_label_text

style radio_vbox:
    spacing gui.pref_button_spacing

style radio_button:
    background im.Scale("images/check_idle.png", 180, 44)
    hover_background im.Scale("images/check_hover.png", 180, 44)
    selected_background im.Scale("images/check_selected.png", 180, 44)
    selected_hover_background im.Scale("images/check_selected_hover.png", 180, 44)
    insensitive_background im.Scale("images/check_idle.png", 180, 44)
    xminimum 180
    xmaximum 180
    yminimum 44
    ymaximum 44
    padding (40, 4, 12, 4)

style radio_button_text:
    color "#312e4b"
    hover_color "#ffffff"
    selected_color "#312e4b"
    selected_hover_color "#ffffff"
    size 16
    yalign 0.5

## Check
style check_label is pref_label
style check_label_text is pref_label_text

style check_vbox:
    spacing gui.pref_button_spacing

style check_button:
    background im.Scale("images/check_idle.png", 180, 44)
    hover_background im.Scale("images/check_hover.png", 180, 44)
    selected_background im.Scale("images/check_selected.png", 180, 44)
    selected_hover_background im.Scale("images/check_selected_hover.png", 180, 44)
    insensitive_background im.Scale("images/check_idle.png", 180, 44)
    xminimum 180
    xmaximum 180
    yminimum 44
    ymaximum 44
    padding (40, 4, 12, 4)

style check_button_text:
    color "#312e4b"
    hover_color "#ffffff"
    selected_color "#312e4b"
    selected_hover_color "#ffffff"
    size 16
    yalign 0.5

## Slider
style slider_label is pref_label
style slider_label_text is pref_label_text

style slider_vbox:
    xsize 280
    spacing 6
    top_margin -20

style slider_slider:
    xsize 260
    left_bar Frame("images/slider_left.png", 4, 0)   # solid gelap = bagian terisi
    right_bar Frame("images/slider_right.png", 4, 0)  # outline kosong = belum terisi
    thumb_offset 0

style slider_button:
    properties gui.button_properties("slider_button")
    yalign 0.5
    left_margin 5

style slider_button_text:
    properties gui.text_properties("slider_button")

## Mute All
style mute_all_button:
    background im.Scale("images/check_idle.png", 180, 44)
    hover_background im.Scale("images/check_hover.png", 180, 44)
    selected_background im.Scale("images/check_selected.png", 180, 44)
    selected_hover_background im.Scale("images/check_selected_hover.png", 180, 44)
    insensitive_background im.Scale("images/check_idle.png", 180, 44)
    xminimum 180
    xmaximum 180
    yminimum 44
    ymaximum 44
    padding (40, 4, 12, 4)

style mute_all_button_text:
    color "#312e4b"
    hover_color "#ffffff"
    selected_color "#312e4b"
    selected_hover_color "#ffffff"
    size 16
    yalign 0.5


## Layar Riwayat ###############################################################
##
## Layar yang menampilkan History dialog kepada pemain. Semenjak tidak ada yang
## spesial tentang layar ini, ini memiliki akses ke history dialog yang di
## simpan di _history_list.
##
## https://www.renpy.org/doc/html/history.html

screen history():

    tag menu

    ## Hindari mempredisi layar ini, ini dapat berukuran sangat besar.
    predict False

    use game_menu(_("Riwayat"), scroll=("vpgrid" if gui.history_height else "viewport"), yinitial=1.0, spacing=gui.history_spacing):

        style_prefix "history"

        

        for h in _history_list:

            window:

                ## Ini menampilkan layar secara semestinya jika history_height
                ## memiliki value None.
                has fixed:
                    yfit True

                if h.who:

                    label h.who:
                        style "history_name"
                        substitute False

                        ## Mengambil warna dari text 'who' dari karakter, jika
                        ## di set.
                        if "color" in h.who_args:
                                text_color "#FF6B6B"

                $ what = renpy.filter_text_tags(h.what, allow=gui.history_allow_tags)
                text what:
                    substitute False

        if not _history_list:
            label _("Riwayat dialog kosong.")


## Ini menentukan tag apa yang diizinkan ditampilkan di layar sejarah/catatan.

define gui.history_allow_tags = { "alt", "noalt", "rt", "rb", "art" }


style history_window is empty

style history_name is gui_label
style history_name_text is gui_label_text
style history_text is gui_text

style history_label is gui_label
style history_label_text is gui_label_text

style history_window:
    xfill True
    ysize gui.history_height

style history_name:
    xpos gui.history_name_xpos
    xanchor gui.history_name_xalign
    ypos gui.history_name_ypos
    xsize gui.history_name_width

style history_name_text:
    min_width gui.history_name_width
    textalign gui.history_name_xalign
    color "#312E4B"

style history_text:
    xpos gui.history_text_xpos
    ypos gui.history_text_ypos
    xanchor gui.history_text_xalign
    xsize gui.history_text_width
    min_width gui.history_text_width
    textalign gui.history_text_xalign
    layout ("subtitle" if gui.history_text_xalign else "tex")
    color "#312E4B"
    

style history_label:
    xfill True

style history_label_text:
    color "#312E4B"
    xalign 0.5


## Layar Bantuan ###############################################################
##
## Layar yang memberikan informasi tentang keyboard dan mouse binding. Ini
## menggunakan layar lain (keyboard_help, mouse_help, and gamepad_help) untuk
## menampilkan bantuan yang sebenarnya.

screen help():

    tag menu

    default device = "keyboard"

    use game_menu(_("Bantuan"), scroll="viewport"):

        style_prefix "help"

        vbox:
            spacing 15

            hbox:

                textbutton _("Papanketik") action SetScreenVariable("device", "keyboard")
                textbutton _("Tetikus") action SetScreenVariable("device", "mouse")

                if GamepadExists():
                    textbutton _("Gamepad") action SetScreenVariable("device", "gamepad")

            if device == "keyboard":
                use keyboard_help
            elif device == "mouse":
                use mouse_help
            elif device == "gamepad":
                use gamepad_help


screen keyboard_help():

    hbox:
        label _("Masukkan")
        text _("Dialog tingkat lanjut dan mengaktifkan antarmuka.")

    hbox:
        label _("Spasi")
        text _("Dialog tingkat lanjut tanpa memilih pilihan.")

    hbox:
        label _("Tombol Panah")
        text _("Navigasi di antarmuka")

    hbox:
        label _("Melarikan diri")
        text _("Akses menu permainan.")

    hbox:
        label _("Ctrl")
        text _("Lompati dialog ketika di tahan.")

    hbox:
        label _("Tab")
        text _("Nyala/Matikan lompati dialog.")

    hbox:
        label _("Halaman Atas")
        text _("Putar mundur ke dialog sebelumnya.")

    hbox:
        label _("Page Down")
        text _("Putar maju ke dialog berikut.")

    hbox:
        label "H"
        text _("Sembunyikan antarmuka.")

    hbox:
        label "S"
        text _("Ambiil tangkapan layar.")

    hbox:
        label "V"
        text _("Nyalakan assisten {a=https://www.renpy.org/l/voicing}suara-sendiri{/a}")

    hbox:
        label "Shift+A"
        text _("Membuka menu aksesibilitas.")


screen mouse_help():

    hbox:
        label _("Klik Kiri")
        text _("Dialog tingkat lanjut dan mengaktifkan antarmuka.")

    hbox:
        label _("Klik Tengah")
        text _("Sembunyikan antarmuka.")

    hbox:
        label _("Klik Kanan")
        text _("Akses menu permainan.")

    hbox:
        label _("Roda Mouse Atas")
        text _("Putar mundur ke dialog sebelumnya.")

    hbox:
        label _("Roda Mouse Bawah")
        text _("Putar maju ke dialog berikut.")


screen gamepad_help():

    hbox:
        label _("Trigger Kanan\nA/Tombol Bawah")
        text _("Dialog tingkat lanjut dan mengaktifkan antarmuka.")

    hbox:
        label _("Trigger Kiri\nBahu Kiri")
        text _("Putar mundur ke dialog sebelumnya.")

    hbox:
        label _("Pundak Kanan")
        text _("Putar maju ke dialog berikut.")

    hbox:
        label _("D-Pad, Stick")
        text _("Navigasi di antarmuka")

    hbox:
        label _("Start, Guide, B/Right Button")
        text _("Akses menu permainan.")

    hbox:
        label _("Y/Tombol Atas")
        text _("Sembunyikan antarmuka.")

    textbutton _("Kalibrasi") action GamepadCalibrate()


style help_button is gui_button
style help_button_text is gui_button_text
style help_label is gui_label
style help_label_text is gui_label_text
style help_text is gui_text

style help_button:
    properties gui.button_properties("help_button")
    xmargin 8

style help_button_text:
    properties gui.text_properties("help_button")

style help_label:
    xsize 250
    right_padding 20

style help_label_text:
    size gui.text_size
    xalign 1.0
    textalign 1.0



################################################################################
## Layar Tambahan
################################################################################


## Layar konfirmasi ############################################################
##
## Layar konfirmasi di panggil ketika Ren'Py mau menanyakan ke pemain pertanyaan
## ya atau tidak.
##
## https://www.renpy.org/doc/html/screen_special.html#confirm

screen confirm(message, yes_action, no_action):

    ## Memastikan layar lain tidak mendapatkan input ketika layar ini di
    ## panggil.
    modal True

    zorder 180

    style_prefix "confirm"

    # add "gui/overlay/confirm.png"

    frame:

        vbox:
            xalign .5
            yalign .5
            spacing 30

            label _(message):
                style "confirm_prompt"
                xalign 0.5

            hbox:
                xalign 0.5
                spacing 100

                textbutton _("Ya") action yes_action
                textbutton _("Tidak") action no_action

    ## Klik kanan dan jawaban escape "Tidak".
    key "game_menu" action no_action


style confirm_frame is gui_frame
style confirm_prompt is gui_prompt
style confirm_prompt_text is gui_prompt_text
style confirm_button is gui_medium_button
style confirm_button_text is gui_medium_button_text

style confirm_frame:
    background Frame(["gui/confirm_frame.png", "gui/frame.png"], gui.confirm_frame_borders, tile=gui.frame_tile)
    padding gui.confirm_frame_borders.padding
    xalign .5
    yalign .5
    xsize 600
    ysize 290

style confirm_prompt_text:
    textalign 0.5
    layout "subtitle"
    color "#312e4b"      # tambahkan ini
    size 22

style confirm_button:
    properties gui.button_properties("confirm_button")
    background Frame(Solid("#312e4b"), 5, 5)
    hover_background Frame(Solid("#6c5fc7"), 5, 5)
    padding (20, 5)

style confirm_button_text:
    properties gui.text_properties("confirm_button")
    color "#ffffff"          # tambahkan ini
    hover_color "#ffffff"
    size 18


## Lompati indikator layar #####################################################
##
## layar skip_indicator di tampilkan untuk mengindikasian proses skipping sedang
## dalam proses.
##
## https://www.renpy.org/doc/html/screen_special.html#skip-indicator

screen skip_indicator():

    zorder 100
    style_prefix "skip"

    frame:

        hbox:
            spacing 6

            text _("Melompati")

            text "▸" at delayed_blink(0.0, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.2, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.4, 1.0) style "skip_triangle"


## transform digunakan untuk mengkedipkan panah setelah yang lain.
transform delayed_blink(delay, cycle):
    alpha .5

    pause delay

    block:
        linear .2 alpha 1.0
        pause .2
        linear .2 alpha 0.5
        pause (cycle - .4)
        repeat


style skip_frame is empty
style skip_text is gui_text
style skip_triangle is skip_text

style skip_frame:
    ypos gui.skip_ypos
    background Frame("gui/skip.png", gui.skip_frame_borders, tile=gui.frame_tile)
    padding gui.skip_frame_borders.padding

style skip_text:
    size gui.notify_text_size

style skip_triangle:
    ## Kami harus menggunakan font yang mempunyai glyph BLACK RIGHT-POINTING
    ## SMALL TRIANGLE didalamnya.
    font "DejaVuSans.ttf"


## Layar pemberitahuan #########################################################
##
## layar notify digunakan untuk menampilkan pesan kepada pemain. (Seperti,
## ketika game di simpan cepat atau screenshot di ambil.)
##
## https://www.renpy.org/doc/html/screen_special.html#notify-screen

screen notify(message):

    zorder 100
    style_prefix "notify"

    frame at notify_appear:
        text "[message!tq]"

    timer 3.25 action Hide('notify')


transform notify_appear:
    on show:
        alpha 0
        linear .25 alpha 1.0
    on hide:
        linear .5 alpha 0.0


style notify_frame is empty
style notify_text is gui_text

style notify_frame:
    ypos gui.notify_ypos

    background Frame("gui/notify.png", gui.notify_frame_borders, tile=gui.frame_tile)
    padding gui.notify_frame_borders.padding

style notify_text:
    properties gui.text_properties("notify")


## Layar NVL ###################################################################
##
## Layar ini digunakan untuk dialog dan menu mode-NVL.
##
## https://www.renpy.org/doc/html/screen_special.html#nvl


screen nvl(dialogue, items=None):

    window:
        style "nvl_window"

        has vbox:
            spacing gui.nvl_spacing

        ## Menampilkan dialog pada vpgrid atau vbox.
        if gui.nvl_height:

            vpgrid:
                cols 1
                yinitial 1.0

                use nvl_dialogue(dialogue)

        else:

            use nvl_dialogue(dialogue)

        ## Menampilkan menu, jika diberikan. Menu dapat ditampilkan dengan tidak
        ## benar jika config.narrator_menu diatur ke True.
        for i in items:

            textbutton i.caption:
                action i.action
                style "nvl_button"

    add SideImage() xalign 0.0 yalign 1.0


screen nvl_dialogue(dialogue):

    for d in dialogue:

        window:
            id d.window_id

            fixed:
                yfit gui.nvl_height is None

                if d.who is not None:

                    text d.who:
                        id d.who_id

                text d.what:
                    id d.what_id


## Ini mengendalikan angka maksimum entri mode-NVL yang dapat di tampilkan
## sekaligus.
define config.nvl_list_length = gui.nvl_list_length

style nvl_window is default
style nvl_entry is default

style nvl_label is say_label
style nvl_dialogue is say_dialogue

style nvl_button is button
style nvl_button_text is button_text

style nvl_window:
    xfill True
    yfill True

    background "gui/nvl.png"
    padding gui.nvl_borders.padding

style nvl_entry:
    xfill True
    ysize gui.nvl_height

style nvl_label:
    xpos gui.nvl_name_xpos
    xanchor gui.nvl_name_xalign
    ypos gui.nvl_name_ypos
    yanchor 0.0
    xsize gui.nvl_name_width
    min_width gui.nvl_name_width
    textalign gui.nvl_name_xalign

style nvl_dialogue:
    xpos gui.nvl_text_xpos
    xanchor gui.nvl_text_xalign
    ypos gui.nvl_text_ypos
    xsize gui.nvl_text_width
    min_width gui.nvl_text_width
    textalign gui.nvl_text_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_thought:
    xpos gui.nvl_thought_xpos
    xanchor gui.nvl_thought_xalign
    ypos gui.nvl_thought_ypos
    xsize gui.nvl_thought_width
    min_width gui.nvl_thought_width
    textalign gui.nvl_thought_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_button:
    properties gui.button_properties("nvl_button")
    xpos gui.nvl_button_xpos
    xanchor gui.nvl_button_xalign

style nvl_button_text:
    properties gui.text_properties("nvl_button")


## Layar gelembung #############################################################
##
## Layar gelembung digunakan untuk menampilkan dialog kepada pemain saat
## menggunakan gelembung ucapan. Layar gelembung mengambil parameter yang sama
## dengan layar ucapkan, harus membuat tampilan dengan id "apa", dan dapat
## membuat tampilan dengan id "kotak nama", "siapa", dan "jendela".
##
## https://www.renpy.org/doc/html/bubble.html#bubble-screen

screen bubble(who, what):
    style_prefix "bubble"

    window:
        id "window"

        if who is not None:

            window:
                id "namebox"
                style "bubble_namebox"

                text who:
                    id "who"

        text what:
            id "what"

        default ctc = None
        showif ctc:
            add ctc

style bubble_window is empty
style bubble_namebox is empty
style bubble_who is default
style bubble_what is default

style bubble_window:
    xpadding 30
    top_padding 5
    bottom_padding 5

style bubble_namebox:
    xalign 0.5

style bubble_who:
    xalign 0.5
    textalign 0.5
    color "#000"

style bubble_what:
    align (0.5, 0.5)
    text_align 0.5
    layout "subtitle"
    color "#000"

define bubble.frame = Frame("gui/bubble.png", 55, 55, 55, 95)
define bubble.thoughtframe = Frame("gui/thoughtbubble.png", 55, 55, 55, 55)

define bubble.properties = {
    "bottom_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=1),
        "window_bottom_padding" : 27,
    },

    "bottom_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=1),
        "window_bottom_padding" : 27,
    },

    "top_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=-1),
        "window_top_padding" : 27,
    },

    "top_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=-1),
        "window_top_padding" : 27,
    },

    "thought" : {
        "window_background" : bubble.thoughtframe,
    }
}

define bubble.expand_area = {
    "bottom_left" : (0, 0, 0, 22),
    "bottom_right" : (0, 0, 0, 22),
    "top_left" : (0, 22, 0, 0),
    "top_right" : (0, 22, 0, 0),
    "thought" : (0, 0, 0, 0),
}



################################################################################
## Versi Mobile(HP/Handphone/Android)
################################################################################

style pref_vbox:
    variant "medium"
    xsize 450

## Semenjak mouse tidak ada, kami mengganti menu cepat dengan yang menggunakan
## tombol yang lebih besar dan sedikit, yang memudahkan untuk di sentuh.
screen quick_menu():
    variant "touch"

    zorder 100

    if quick_menu and not renpy.get_screen("choice"):

        hbox:
            style_prefix "quick"
            style "quick_menu"

            # HISTORY
            imagebutton:
                idle im.Scale("images/btn_light_history_idle.png", 40, 40)
                hover im.Scale("images/btn_light_history_hover.png", 40, 40)
                action ShowMenu("history")
                xoffset -330
                yoffset -130

            # SKIP
            imagebutton:
                idle im.Scale("images/btn_light_skip_idle.png", 40, 40)
                hover im.Scale("images/btn_light_skip_hover.png", 40, 40)
                action Skip()
                alternate Skip(fast=True, confirm=True)
                xoffset 490
                yoffset -80

            # AUTO
            imagebutton:
                idle im.Scale("images/btn_light_continue_idle.png", 40, 40)
                hover im.Scale("images/btn_light_continue_hover.png", 40, 40)
                action Preference("auto-forward", "toggle")
                xoffset 450
                yoffset -130

            # SAVE
            imagebutton:
                idle im.Scale("images/btn_light_save_idle.png", 40, 40)
                hover im.Scale("images/btn_light_save_hover.png", 40, 40)
                action ShowMenu("save")
                xoffset 410
                yoffset -30

            # LOAD
            imagebutton:
                idle im.Scale("images/btn_light_load_idle.png", 40, 40)
                hover im.Scale("images/btn_light_load_hover.png", 40, 40)
                action QuickLoad()
                xoffset -490
                yoffset -80

            # OPTIONS
            imagebutton:
                idle im.Scale("images/btn_light_options_idle.png", 40, 40)
                hover im.Scale("images/btn_light_options_hover.png", 40, 40)
                action ShowMenu("preferences")
                xoffset -530
                yoffset -30


style window:
    variant "small"
    background "gui/phone/textbox.png"

style radio_button:
    variant "small"
    foreground "gui/phone/button/radio_[prefix_]foreground.png"

style check_button:
    variant "small"
    foreground "gui/phone/button/check_[prefix_]foreground.png"

style nvl_window:
    variant "small"
    background "gui/phone/nvl.png"

style main_menu_frame:
    variant "small"
    background None

style game_menu_outer_frame:
    variant "small"
    background None

style game_menu_navigation_frame:
    variant "small"
    xsize 340

style game_menu_content_frame:
    variant "small"
    top_margin 0

style game_menu_viewport:
    variant "small"
    xsize 870

style pref_vbox:
    variant "small"
    xsize 400

style bar:
    variant "small"
    ysize gui.bar_size
    left_bar Frame("gui/phone/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/phone/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    variant "small"
    xsize gui.bar_size
    top_bar Frame("gui/phone/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/phone/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    variant "small"
    ysize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    variant "small"
    xsize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    variant "small"
    ysize gui.slider_size
    base_bar Frame("gui/phone/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/horizontal_[prefix_]thumb.png"

style vslider:
    variant "small"
    xsize gui.slider_size
    base_bar Frame("gui/phone/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/vertical_[prefix_]thumb.png"

style slider_vbox:
    variant "small"
    xsize None

style slider_slider:
    variant "small"
    xsize 260


####################################################################################
##SCREEN CHAPTER 1 - 3
###################################################################################
screen chapter_select():

    tag menu

    add Transform(
        "images/bg_chapter.png",
        size=(config.screen_width, config.screen_height)
    )

    add "images/title_chapter.png":
        xalign 0.5
        ypos -30
        zoom 0.50

    hbox:
        xpos 120
        ypos 230
        spacing 120
        


        # CHAPTER 1
        imagebutton:
            xalign 0.5
            idle Transform("images/chapter1.png",)
            hover Transform("images/chapter1.png",)
            action Start("chapter1")
            at button_zoom_smooth
          
        # CHAPTER 2
        if persistent.chapter2_unlocked:
            imagebutton:
                xalign 0.5
                yalign 0.5
                idle Transform("images/chapter2_unlock.png")
                hover Transform("images/chapter2_unlock.png")
                action Start("chapter2")
                at button_zoom_smooth
        else:
            imagebutton:
                xalign 0.5
                idle Transform("images/chapter2.png", zoom=0.7)
                action NullAction()
        
        # CHAPTER 3
        if persistent.chapter3_unlocked:
            imagebutton:
                idle Transform("images/chapter3_unlock.png")
                hover Transform("images/chapter3_unlock.png")
                action Start("chapter3")
                at button_zoom_smooth
        else:
            imagebutton:
                idle Transform("images/chapter3.png", zoom=0.7)
                action NullAction()

        # Tombol kembali
    imagebutton:
        idle "images/button back.png"
        hover "images/hover back.png"
        action Return()
        hovered Play("sound", "audio/hover.ogg")
        at Transform(zoom=0.2)
        xpos 20
        ypos 50

    # Tombol reset chapter
    imagebutton:
        idle "images/reset_idle.png"   
        hover "images/reset_hover.png"  
        action Confirm(_("Apakah Anda yakin ingin mengulang dari Chapter 1? (Progress chapter lainnya akan dikunci kembali)"), [SetField(persistent, "chapter2_unlocked", False), SetField(persistent, "chapter3_unlocked", False), Notify(_("Progress telah direset ke Chapter 1!"))])
        hovered Play("sound", "audio/hover.ogg") 
        at Transform(zoom=0.2)
        
        
        xanchor 1.0
        xpos 1260
        ypos 50

transform button_zoom_smooth:
    zoom 0.7
    on hover:
        easeout 0.2 zoom 0.74  # easeout untuk efek lebih natural
    on idle:
        easein 0.2 zoom 0.7