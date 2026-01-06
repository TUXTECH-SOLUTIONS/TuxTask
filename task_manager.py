import sys
import psutil
import gi
gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')
from gi.repository import Gtk, Gio, Adw, GLib, Gdk

CSS = """
window { background-color: #050505; }
label { color: #00ff41; font-family: 'Courier New', monospace; }
.title-label { font-size: 24px; font-weight: bold; color: #ffb000; text-shadow: 0 0 10px #ffb000; }
.process-row { 
    background: rgba(255, 255, 255, 0.03); 
    border-bottom: 1px solid #1a1a1a; 
    padding: 8px;
}
.process-row:hover { background: rgba(0, 255, 65, 0.08); }
.cpu-label { color: #ffb000; font-weight: bold; }
button.kill-btn { 
    background: rgba(255, 0, 0, 0.1); 
    border: 1px solid #ff4444; 
    color: #ff4444;
    font-size: 0.7rem;
    padding: 2px 8px;
}
button.kill-btn:hover { background: #ff4444; color: white; }
button.exit-btn {
    background: rgba(255, 176, 0, 0.1);
    border: 1px solid #ffb000;
    color: #ffb000;
    padding: 10px;
    font-weight: bold;
}
button.exit-btn:hover { background: #ffb000; color: #000; }
separator { background-color: #333; margin: 10px 0; }
"""

class TuxTaskApp(Adw.Application):
    def __init__(self):
        super().__init__(application_id='io.kiber.tuxtask',
                         flags=Gio.ApplicationFlags.FLAGS_NONE)

    def do_activate(self):
        display = Gdk.Display.get_default()
        provider = Gtk.CssProvider()
        provider.load_from_data(CSS.encode())
        Gtk.StyleContext.add_provider_for_display(display, provider, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)

        self.win = Adw.ApplicationWindow(application=self)
        self.win.set_title("TuxTask Manager")
        self.win.set_default_size(600, 750)

        main_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        self.win.set_content(main_box)

        # Контентная область
        content = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=15)
        content.set_margin_top(25); content.set_margin_bottom(25)
        content.set_margin_start(25); content.set_margin_end(25)
        main_box.append(content)

        title = Gtk.Label(label="> TUX_TASK_MANAGER_v1.0")
        title.add_css_class("title-label")
        content.append(title)

        box_info = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        box_info.append(Gtk.Label(label="PID     NAME"))
        spacer = Gtk.Box(); spacer.set_hexpand(True); box_info.append(spacer)
        box_info.append(Gtk.Label(label="CPU%   RAM%   ACTION"))
        content.append(box_info)
        content.append(Gtk.Separator())

        # Скролл-зона для процессов
        scrolled = Gtk.ScrolledWindow()
        scrolled.set_vexpand(True)
        self.task_list = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        scrolled.set_child(self.task_list)
        content.append(scrolled)

        content.append(Gtk.Separator())
        
        self.status_label = Gtk.Label(label="INITIALIZING...")
        content.append(self.status_label)

        # КНОПКА ЗАКРЫТИЯ
        btn_exit = Gtk.Button(label="[ EXIT_SESSION ]")
        btn_exit.add_css_class("exit-btn")
        btn_exit.connect("clicked", lambda x: self.win.close())
        content.append(btn_exit)

        # Цикл обновления
        GLib.timeout_add(2000, self.refresh_tasks)
        self.refresh_tasks()

        self.win.present()

    def refresh_tasks(self):
        while self.task_list.get_first_child():
            self.task_list.remove(self.task_list.get_first_child())

        processes = []
        for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
            try:
                processes.append(proc.info)
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
        
        processes.sort(key=lambda x: x['cpu_percent'], reverse=True)

        for p in processes[:30]:
            row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
            row.add_css_class("process-row")

            lbl_name = Gtk.Label(label=f"{p['pid']:<7} {p['name'][:18]}")
            lbl_name.set_halign(Gtk.Align.START)
            
            lbl_cpu = Gtk.Label(label=f"{p['cpu_percent']:>5.1f}%")
            lbl_cpu.add_css_class("cpu-label")
            
            lbl_ram = Gtk.Label(label=f"{p['memory_percent']:>5.1f}%")

            kill_btn = Gtk.Button(label="KILL")
            kill_btn.add_css_class("kill-btn")
            kill_btn.connect("clicked", self.on_kill_clicked, p['pid'])

            spacer = Gtk.Box(); spacer.set_hexpand(True)

            row.append(lbl_name)
            row.append(spacer)
            row.append(lbl_cpu)
            row.append(lbl_ram)
            row.append(kill_btn)
            
            self.task_list.append(row)

        self.status_label.set_label(f"SYSTEM_LOAD: OPTIMAL // TASKS: {len(psutil.pids())}")
        return True

    def on_kill_clicked(self, button, pid):
        try:
            proc = psutil.Process(pid)
            proc.terminate()
            self.status_label.set_label(f"TASK {pid} TERMINATED")
            self.refresh_tasks()
        except psutil.AccessDenied:
            self.status_label.set_label(f"ERROR: ACCESS DENIED FOR PID {pid}")
        except Exception:
            self.status_label.set_label("ERROR: COULD NOT KILL TASK")

if __name__ == "__main__":
    app = TuxTaskApp()
    app.run(sys.argv)
