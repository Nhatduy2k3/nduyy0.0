from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.clock import Clock
from kivy.graphics import Color, Rectangle

class TuTienApp(App):
    def build(self):
        # Thông số tu luyện
        self.tu_vi = 0
        self.cap_do = 1
        self.linh_thach = 0
        self.binh_canh = 100
        self.is_auto = False
        
        # Danh sách cảnh giới
        self.canh_gioi_list = ["Phàm Nhân", "Luyện Khí", "Trúc Cơ", "Kim Đan", "Nguyên Anh", "Hóa Thần"]

        layout = BoxLayout(orientation='vertical', padding=40, spacing=25)

        # Hiển thị Cảnh Giới & Tu Vi
        self.label_title = Label(text="--- ĐẠI ĐẠO ĐỘC TÔN ---", font_size='20sp', color=(1, 0.8, 0, 1))
        self.label_info = Label(text=self.get_status_text(), font_size='24sp', halign='center')
        
        layout.add_widget(self.label_title)
        layout.add_widget(self.label_info)

        # Nút Hấp Thụ Linh Khí (Gõ thủ công)
        btn_tu_luyen = Button(text="HẤP THỤ LINH KHÍ", size_hint=(1, 0.3), background_color=(0.2, 0.6, 1, 1))
        btn_tu_luyen.bind(on_press=self.tu_luyen_thu_cong)
        layout.add_widget(btn_tu_luyen)

        # Nút Bế Quan (Auto)
        self.btn_auto = Button(text="BẾ QUAN TU LUYỆN", size_hint=(1, 0.3))
        self.btn_auto.bind(on_press=self.toggle_auto)
        layout.add_widget(self.btn_auto)

        # Nút Đột Phá
        self.btn_up = Button(text=f"ĐỘT PHÁ (Cần {self.binh_canh} Tu Vi)", size_hint=(1, 0.3), background_color=(0.8, 0.2, 0.2, 1))
        self.btn_up.bind(on_press=self.dot_pha)
        layout.add_widget(self.btn_up)

        return layout

    def get_status_text(self):
        idx = (self.cap_do - 1) // 9
        tang = (self.cap_do - 1) % 9 + 1
        ten_cg = self.canh_gioi_list[idx] if idx < len(self.canh_gioi_list) else "Tiên Nhân"
        return f"✨ Cảnh Giới: {ten_cg} - Tầng {tang}\n🌀 Tu Vi: {self.tu_vi}"

    def tu_luyen_thu_cong(self, instance):
        if self.tu_vi < self.binh_canh:
            self.tu_vi += 1
            self.label_info.text = self.get_status_text()

    def toggle_auto(self, instance):
        self.is_auto = not self.is_auto
        if self.is_auto:
            self.btn_auto.text = "⚡ ĐANG TRONG TRẠNG THÁI NGỘ ĐẠO..."
            Clock.schedule_interval(self.auto_tick, 0.3) # Tốc độ auto
        else:
            self.btn_auto.text = "BẾ QUAN TU LUYỆN"
            Clock.unschedule(self.auto_tick)

    def auto_tick(self, dt):
        if self.tu_vi < self.binh_canh:
            self.tu_vi += 1
            self.label_info.text = self.get_status_text()
        else:
            self.toggle_auto(None)
            self.label_info.text = self.get_status_text() + "\n⚠️ Bình cảnh đã tới!"

    def dot_pha(self, instance):
        if self.tu_vi >= self.binh_canh:
            self.tu_vi -= self.binh_canh
            self.cap_do += 1
            self.binh_canh = int(self.binh_canh * 1.8)
            self.label_info.text = self.get_status_text()
            self.btn_up.text = f"ĐỘT PHÁ (Cần {self.binh_canh} Tu Vi)"
        else:
            self.label_info.text = self.get_status_text() + "\n❌ Tu vi chưa đủ!"

if __name__ == '__main__':
    TuTienApp().run()