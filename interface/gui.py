"""
MemoryBox - Graphical User Interface
Lavender Breeze desktop interface built with CustomTkinter.
"""

import customtkinter as ctk
from tkinter import messagebox
from datetime import datetime

from models.enums import Category, Mood, MemoryAction


COLORS = {
    "background": "#F7F6FC",
    "sidebar": "#FFFFFF",
    "white": "#FFFFFF",
    "primary": "#8B75D7",
    "primary_hover": "#7660C5",
    "light_purple": "#EEE9FF",
    "soft_purple": "#F4F0FF",
    "text": "#382B62",
    "secondary_text": "#9188A7",
    "border": "#ECE8F4",
    "mint": "#E4F5EC",
    "mint_text": "#4D9B78",
    "peach": "#FFF0E7",
    "peach_text": "#D58B62",
    "blue": "#EAF1FF",
    "blue_text": "#6687C5",
    "pink": "#FCECF3",
    "pink_text": "#C77B9C",
    "danger": "#D96B78",
    "danger_hover": "#BF5664",
}


class MemoryBoxGUI(ctk.CTk):
    def __init__(self, manager, search_service, timeline_service, summary_service):
        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")
        super().__init__()

        self.manager = manager
        self.search_service = search_service
        self.timeline_service = timeline_service
        self.summary_service = summary_service
        self.current_page = "Dashboard"
        self.search_query = ""
        self.status_filter = "ALL"
        self.category_filter = "ALL"
        self.mood_filter = "ALL"

        self.title("MemoryBox - Your Memories")
        self.geometry("1280x820")
        self.minsize(1050, 680)
        self.configure(fg_color=COLORS["background"])
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self._build_sidebar()
        self._build_workspace()
        self.navigate("Dashboard")

    # ------------------------- Layout -------------------------

    def _build_sidebar(self):
        self.sidebar = ctk.CTkFrame(
            self, width=245, corner_radius=0, fg_color=COLORS["sidebar"],
            border_width=1, border_color=COLORS["border"]
        )
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)

        brand = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        brand.pack(fill="x", padx=22, pady=(30, 35))

        ctk.CTkLabel(
            brand, text="M", width=43, height=43, corner_radius=13,
            fg_color=COLORS["primary"], text_color="white",
            font=("Segoe UI", 23, "bold")
        ).pack(side="left")

        brand_text = ctk.CTkFrame(brand, fg_color="transparent")
        brand_text.pack(side="left", padx=11)
        ctk.CTkLabel(
            brand_text, text="MemoryBox", font=("Segoe UI", 20, "bold"),
            text_color=COLORS["text"]
        ).pack(anchor="w")
        ctk.CTkLabel(
            brand_text, text="YOUR PERSONAL MEMORY SPACE",
            font=("Segoe UI", 8, "bold"),
            text_color=COLORS["secondary_text"]
        ).pack(anchor="w")

        ctk.CTkLabel(
            self.sidebar, text="WORKSPACE", font=("Segoe UI", 10, "bold"),
            text_color=COLORS["secondary_text"]
        ).pack(anchor="w", padx=25, pady=(0, 12))

        self.nav_buttons = {}
        navigation = [
            ("Dashboard", "⌂"), ("All Memories", "▤"),
            ("Important", "☆"), ("Timeline", "◷"),
            ("Archive", "▣"), ("Trash", "♲")
        ]
        for name, symbol in navigation:
            button = ctk.CTkButton(
                self.sidebar, text=f"   {symbol}     {name}", anchor="w",
                height=43, corner_radius=10, fg_color="transparent",
                hover_color=COLORS["soft_purple"],
                text_color=COLORS["secondary_text"],
                font=("Segoe UI", 13),
                command=lambda page=name: self.navigate(page)
            )
            button.pack(fill="x", padx=15, pady=3)
            self.nav_buttons[name] = button

        bottom = ctk.CTkFrame(
            self.sidebar, fg_color=COLORS["soft_purple"], corner_radius=14
        )
        bottom.pack(side="bottom", fill="x", padx=15, pady=20)
        ctk.CTkLabel(
            bottom, text="Your memories matter.",
            font=("Segoe UI", 12, "bold"), text_color=COLORS["text"]
        ).pack(anchor="w", padx=13, pady=(13, 3))
        ctk.CTkLabel(
            bottom, text="Keep your little moments safe\nand beautifully organized.",
            font=("Segoe UI", 10), text_color=COLORS["secondary_text"],
            justify="left"
        ).pack(anchor="w", padx=13, pady=(0, 13))

    def _build_workspace(self):
        self.workspace = ctk.CTkFrame(
            self, fg_color=COLORS["background"], corner_radius=0
        )
        self.workspace.grid(row=0, column=1, sticky="nsew")
        self.workspace.grid_columnconfigure(0, weight=1)
        self.workspace.grid_rowconfigure(1, weight=1)

        self.header = ctk.CTkFrame(
            self.workspace, height=82, fg_color=COLORS["white"],
            corner_radius=0, border_width=1, border_color=COLORS["border"]
        )
        self.header.grid(row=0, column=0, sticky="ew")
        self.header.grid_propagate(False)

        self.page_title = ctk.CTkLabel(
            self.header, text="Dashboard", font=("Segoe UI", 23, "bold"),
            text_color=COLORS["text"]
        )
        self.page_title.pack(side="left", padx=30)

        self.new_memory_button = ctk.CTkButton(
            self.header, text="+  New Memory", width=145, height=40,
            corner_radius=10, fg_color=COLORS["primary"],
            hover_color=COLORS["primary_hover"],
            font=("Segoe UI", 12, "bold"), command=self._open_create_form
        )
        self.new_memory_button.pack(side="right", padx=25, pady=20)

        self.content = ctk.CTkScrollableFrame(
            self.workspace, fg_color="transparent", corner_radius=0
        )
        self.content.grid(
            row=1, column=0, sticky="nsew", padx=25, pady=22
        )

    # ------------------------- Navigation -------------------------

    def navigate(self, page):
        self.current_page = page
        self.page_title.configure(text=page)

        for name, button in self.nav_buttons.items():
            if name == page:
                button.configure(
                    fg_color=COLORS["light_purple"],
                    text_color=COLORS["primary"],
                    font=("Segoe UI", 13, "bold")
                )
            else:
                button.configure(
                    fg_color="transparent",
                    text_color=COLORS["secondary_text"],
                    font=("Segoe UI", 13)
                )

        if page == "Dashboard":
            self.show_dashboard()
        elif page == "All Memories":
            self.show_memory_list("ALL")
        elif page == "Important":
            self.show_memory_list("IMPORTANT")
        elif page == "Timeline":
            self.show_timeline()
        elif page == "Archive":
            self.show_memory_list("ARCHIVED")
        elif page == "Trash":
            self.show_memory_list("TRASHED")

    def _clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def refresh(self):
        self.navigate(self.current_page)

    # ------------------------- Shared UI helpers -------------------------

    def _section_title(self, parent, title, subtitle=None):
        ctk.CTkLabel(
            parent, text=title, font=("Segoe UI", 19, "bold"),
            text_color=COLORS["text"]
        ).pack(anchor="w")
        if subtitle:
            ctk.CTkLabel(
                parent, text=subtitle, font=("Segoe UI", 11),
                text_color=COLORS["secondary_text"]
            ).pack(anchor="w", pady=(3, 12))

    def _empty_state(self, title, subtitle):
        frame = ctk.CTkFrame(
            self.content, fg_color=COLORS["white"], corner_radius=15,
            border_width=1, border_color=COLORS["border"]
        )
        frame.pack(fill="x", pady=25)
        ctk.CTkLabel(
            frame, text="✧", font=("Segoe UI", 42),
            text_color=COLORS["primary"]
        ).pack(pady=(25, 5))
        ctk.CTkLabel(
            frame, text=title, font=("Segoe UI", 17, "bold"),
            text_color=COLORS["text"]
        ).pack(pady=4)
        ctk.CTkLabel(
            frame, text=subtitle, font=("Segoe UI", 11),
            text_color=COLORS["secondary_text"]
        ).pack(pady=(0, 25))

    def _make_button(self, parent, text, command, kind="secondary", width=110):
        if kind == "primary":
            fg, hover, txt = COLORS["primary"], COLORS["primary_hover"], "white"
        elif kind == "danger":
            fg, hover, txt = COLORS["danger"], COLORS["danger_hover"], "white"
        else:
            fg, hover, txt = COLORS["light_purple"], COLORS["soft_purple"], COLORS["primary"]
        return ctk.CTkButton(
            parent, text=text, command=command, width=width, height=32,
            corner_radius=8, fg_color=fg, hover_color=hover,
            text_color=txt, font=("Segoe UI", 10, "bold")
        )

    # ------------------------- Dashboard -------------------------

    def show_dashboard(self):
        self._clear_content()
        summary = self.summary_service.build()
        memories = self.manager.all_memories()

        welcome = ctk.CTkFrame(self.content, fg_color="transparent")
        welcome.pack(fill="x", pady=(0, 22))
        ctk.CTkLabel(
            welcome, text="Good to see you again!",
            font=("Segoe UI", 25, "bold"), text_color=COLORS["text"]
        ).pack(anchor="w")
        ctk.CTkLabel(
            welcome, text="Every memory tells a part of your story.",
            font=("Segoe UI", 13), text_color=COLORS["secondary_text"]
        ).pack(anchor="w", pady=(5, 0))

        stats = [
            ("Total Memories", summary["total"], "▤", COLORS["light_purple"], COLORS["primary"]),
            ("Active Memories", summary["active"], "◷", COLORS["mint"], COLORS["mint_text"]),
            ("Important", summary["important"], "☆", COLORS["peach"], COLORS["peach_text"]),
            ("Archived", summary["archived"], "▣", COLORS["blue"], COLORS["blue_text"]),
        ]
        stats_frame = ctk.CTkFrame(self.content, fg_color="transparent")
        stats_frame.pack(fill="x", pady=(0, 25))
        for index, item in enumerate(stats):
            title, value, symbol, bg, fg = item
            stats_frame.grid_columnconfigure(index, weight=1)
            card = ctk.CTkFrame(
                stats_frame, fg_color=COLORS["white"], corner_radius=14,
                border_width=1, border_color=COLORS["border"]
            )
            card.grid(row=0, column=index, sticky="nsew", padx=(0 if index == 0 else 7, 7))
            ctk.CTkLabel(
                card, text=symbol, width=37, height=37, corner_radius=10,
                fg_color=bg, text_color=fg, font=("Segoe UI", 20)
            ).pack(anchor="w", padx=16, pady=(16, 10))
            ctk.CTkLabel(
                card, text=str(value), font=("Segoe UI", 25, "bold"),
                text_color=COLORS["text"]
            ).pack(anchor="w", padx=16)
            ctk.CTkLabel(
                card, text=title, font=("Segoe UI", 11),
                text_color=COLORS["secondary_text"]
            ).pack(anchor="w", padx=16, pady=(2, 16))

        section = ctk.CTkFrame(self.content, fg_color="transparent")
        section.pack(fill="x", pady=(0, 12))
        ctk.CTkLabel(
            section, text="Recent Memories", font=("Segoe UI", 18, "bold"),
            text_color=COLORS["text"]
        ).pack(side="left")
        ctk.CTkButton(
            section, text="View all →", width=90, height=30,
            fg_color="transparent", hover_color=COLORS["light_purple"],
            text_color=COLORS["primary"],
            command=lambda: self.navigate("All Memories")
        ).pack(side="right")

        active = [m for m in memories if m.status.value == "ACTIVE"]
        recent = sorted(active, key=lambda m: m.date, reverse=True)[:5]
        if not recent:
            self._empty_state("No memories yet", "Create your first memory to start your collection.")
        else:
            for memory in recent:
                self._memory_card(memory)

        ctk.CTkLabel(
            self.content, text="Memories by Category",
            font=("Segoe UI", 18, "bold"), text_color=COLORS["text"]
        ).pack(anchor="w", pady=(25, 12))

        category_frame = ctk.CTkFrame(
            self.content, fg_color=COLORS["white"], corner_radius=14,
            border_width=1, border_color=COLORS["border"]
        )
        category_frame.pack(fill="x", pady=(0, 20))
        categories = summary.get("categories", {})
        if not categories:
            ctk.CTkLabel(
                category_frame, text="No category data available.",
                text_color=COLORS["secondary_text"]
            ).pack(pady=20)
        else:
            for category, count in sorted(categories.items()):
                row = ctk.CTkFrame(category_frame, fg_color="transparent")
                row.pack(fill="x", padx=18, pady=9)
                ctk.CTkLabel(
                    row, text=category.title(), font=("Segoe UI", 12),
                    text_color=COLORS["text"]
                ).pack(side="left")
                ctk.CTkLabel(
                    row, text=str(count), font=("Segoe UI", 12, "bold"),
                    text_color=COLORS["primary"]
                ).pack(side="right")

    # ------------------------- Search and filters -------------------------

    def _build_filter_bar(self):
        bar = ctk.CTkFrame(
            self.content, fg_color=COLORS["white"], corner_radius=12,
            border_width=1, border_color=COLORS["border"]
        )
        bar.pack(fill="x", pady=(0, 16))

        self.search_entry = ctk.CTkEntry(
            bar, placeholder_text="Search titles and descriptions...",
            height=38, width=270, corner_radius=9,
            border_color=COLORS["border"], fg_color=COLORS["background"],
            text_color=COLORS["text"]
        )
        self.search_entry.pack(side="left", padx=(12, 8), pady=12)
        self.search_entry.bind("<Return>", lambda _event: self._apply_filters())

        self.status_menu = ctk.CTkOptionMenu(
            bar, values=["ALL", "ACTIVE", "ARCHIVED", "TRASHED"],
            width=125, height=36, fg_color=COLORS["light_purple"],
            button_color=COLORS["primary"], button_hover_color=COLORS["primary_hover"],
            text_color=COLORS["text"], command=lambda _v: self._apply_filters()
        )
        self.status_menu.set("ALL")
        self.status_menu.pack(side="left", padx=5, pady=12)

        self.category_menu = ctk.CTkOptionMenu(
            bar, values=["ALL"] + [x.name for x in Category],
            width=145, height=36, fg_color=COLORS["light_purple"],
            button_color=COLORS["primary"], button_hover_color=COLORS["primary_hover"],
            text_color=COLORS["text"], command=lambda _v: self._apply_filters()
        )
        self.category_menu.set("ALL")
        self.category_menu.pack(side="left", padx=5, pady=12)

        self.mood_menu = ctk.CTkOptionMenu(
            bar, values=["ALL"] + [x.name for x in Mood],
            width=125, height=36, fg_color=COLORS["light_purple"],
            button_color=COLORS["primary"], button_hover_color=COLORS["primary_hover"],
            text_color=COLORS["text"], command=lambda _v: self._apply_filters()
        )
        self.mood_menu.set("ALL")
        self.mood_menu.pack(side="left", padx=5, pady=12)

        self._make_button(bar, "Search", self._apply_filters, "primary", 80).pack(side="left", padx=8)
        self._make_button(bar, "Reset", self._reset_filters, "secondary", 70).pack(side="left", padx=(0, 10))

    def _reset_filters(self):
        self.search_entry.delete(0, "end")
        self.status_menu.set("ALL")
        self.category_menu.set("ALL")
        self.mood_menu.set("ALL")
        self._apply_filters()

    def _apply_filters(self):
        query = self.search_entry.get().strip()
        status = self.status_menu.get()
        category = self.category_menu.get()
        mood = self.mood_menu.get()

        if query and self.current_page == "Trash":
            needle = query.casefold()
            selected = [
                m for m in self.manager.all_memories()
                if needle in m.title.casefold() or needle in m.description.casefold()
            ]
        elif query:
            selected = self.search_service.search(query)
        else:
            selected = self.manager.all_memories()

        if self.current_page == "Important":
            selected = [m for m in selected if m.is_important]
        elif self.current_page == "Archive":
            selected = [m for m in selected if m.status.value == "ARCHIVED"]
        elif self.current_page == "Trash":
            selected = [m for m in selected if m.status.value == "TRASHED"]
        elif self.current_page == "All Memories":
            selected = [m for m in selected if m.status.value != "TRASHED"]

        if status != "ALL":
            selected = [m for m in selected if m.status.value == status]
        if category != "ALL":
            selected = [m for m in selected if m.category.value == category]
        if mood != "ALL":
            selected = [m for m in selected if m.mood.value == mood]

        self._render_memory_results(selected)

    def _render_memory_results(self, selected):
        for widget in self.results_frame.winfo_children():
            widget.destroy()
        selected = sorted(selected, key=lambda m: m.date, reverse=True)
        ctk.CTkLabel(
            self.results_frame, text=f"{len(selected)} memories found",
            font=("Segoe UI", 12), text_color=COLORS["secondary_text"]
        ).pack(anchor="w", pady=(0, 10))
        if not selected:
            empty = ctk.CTkFrame(
                self.results_frame, fg_color=COLORS["white"], corner_radius=15,
                border_width=1, border_color=COLORS["border"]
            )
            empty.pack(fill="x", pady=18)
            ctk.CTkLabel(
                empty, text="✧", font=("Segoe UI", 38),
                text_color=COLORS["primary"]
            ).pack(pady=(22, 4))
            ctk.CTkLabel(
                empty, text="No matching memories",
                font=("Segoe UI", 16, "bold"), text_color=COLORS["text"]
            ).pack(pady=4)
            ctk.CTkLabel(
                empty, text="Try changing your search or filters.",
                font=("Segoe UI", 11), text_color=COLORS["secondary_text"]
            ).pack(pady=(0, 22))
            return
        for memory in selected:
            self._memory_card(memory, parent=self.results_frame)

    # ------------------------- Memory lists and timeline -------------------------

    def show_memory_list(self, filter_type):
        self._clear_content()
        self._build_filter_bar()
        self.results_frame = ctk.CTkFrame(self.content, fg_color="transparent")
        self.results_frame.pack(fill="x")
        self._apply_filters()

    def show_timeline(self):
        self._clear_content()
        memories = self.timeline_service.build()
        self._section_title(self.content, "Your Memory Timeline", "Your memories arranged by date.")
        if not memories:
            self._empty_state("Your timeline is empty", "Save a memory to start your journey.")
            return
        for memory in memories:
            self._memory_card(memory)

    # ------------------------- Memory cards and details -------------------------

    def _memory_card(self, memory, parent=None):
        parent = parent or self.content
        card = ctk.CTkFrame(
            parent, fg_color=COLORS["white"], corner_radius=13,
            border_width=1, border_color=COLORS["border"]
        )
        card.pack(fill="x", pady=6)

        top = ctk.CTkFrame(card, fg_color="transparent")
        top.pack(fill="x", padx=17, pady=(14, 5))
        ctk.CTkLabel(
            top, text=memory.title, font=("Segoe UI", 14, "bold"),
            text_color=COLORS["text"], anchor="w"
        ).pack(side="left", fill="x", expand=True)
        if memory.is_important:
            ctk.CTkLabel(
                top, text="★ IMPORTANT", font=("Segoe UI", 9, "bold"),
                text_color=COLORS["peach_text"]
            ).pack(side="right")

        description = memory.description
        if len(description) > 140:
            description = description[:137] + "..."
        ctk.CTkLabel(
            card, text=description, font=("Segoe UI", 11),
            text_color=COLORS["secondary_text"], anchor="w",
            justify="left", wraplength=850
        ).pack(fill="x", padx=17, pady=5)

        bottom = ctk.CTkFrame(card, fg_color="transparent")
        bottom.pack(fill="x", padx=17, pady=(5, 13))
        metadata = (
            f"{memory.id}  •  {memory.date}  •  "
            f"{memory.category.value.title()}  •  {memory.mood.value.title()}"
        )
        ctk.CTkLabel(
            bottom, text=metadata, font=("Segoe UI", 10),
            text_color=COLORS["secondary_text"]
        ).pack(side="left")
        self._make_button(
            bottom, "View / Manage", lambda m=memory: self._show_details(m),
            "secondary", 120
        ).pack(side="right")

    def _show_details(self, memory):
        window = ctk.CTkToplevel(self)
        window.title("Memory Details")
        window.geometry("560x650")
        window.minsize(500, 580)
        window.configure(fg_color=COLORS["background"])
        window.transient(self)
        window.grab_set()

        ctk.CTkLabel(
            window, text=memory.title, font=("Segoe UI", 21, "bold"),
            text_color=COLORS["text"], wraplength=490
        ).pack(anchor="w", padx=25, pady=(24, 10))

        details = [
            ("Memory ID", memory.id), ("Date", memory.date),
            ("Category", memory.category.value), ("Mood", memory.mood.value),
            ("Status", memory.status.value),
            ("Important", "Yes" if memory.is_important else "No")
        ]
        for label, value in details:
            row = ctk.CTkFrame(window, fg_color="transparent")
            row.pack(fill="x", padx=25, pady=3)
            ctk.CTkLabel(
                row, text=label, text_color=COLORS["secondary_text"],
                font=("Segoe UI", 11)
            ).pack(side="left")
            ctk.CTkLabel(
                row, text=str(value), text_color=COLORS["text"],
                font=("Segoe UI", 11, "bold")
            ).pack(side="right")

        ctk.CTkLabel(
            window, text="Description", font=("Segoe UI", 13, "bold"),
            text_color=COLORS["text"]
        ).pack(anchor="w", padx=25, pady=(17, 5))
        description_box = ctk.CTkTextbox(
            window, height=115, corner_radius=10, fg_color=COLORS["white"],
            text_color=COLORS["text"], border_width=1,
            border_color=COLORS["border"], font=("Segoe UI", 11)
        )
        description_box.pack(fill="x", padx=25)
        description_box.insert("1.0", memory.description)
        description_box.configure(state="disabled")

        actions = ctk.CTkFrame(window, fg_color="transparent")
        actions.pack(fill="x", padx=25, pady=(18, 10))

        if memory.status.value != "TRASHED":
            self._make_button(
                actions, "Edit", lambda: self._open_edit_form(memory, window),
                "primary", 85
            ).pack(side="left", padx=(0, 7))
            label = "Unmark Important" if memory.is_important else "Mark Important"
            self._make_button(
                actions, label,
                lambda: self._toggle_important(memory, window),
                "secondary", 135
            ).pack(side="left", padx=4)

        if memory.status.value == "ACTIVE":
            self._make_button(
                actions, "Archive",
                lambda: self._perform_state_action(memory, MemoryAction.ARCHIVE, window),
                "secondary", 85
            ).pack(side="left", padx=4)
            self._make_button(
                actions, "Move to Trash",
                lambda: self._perform_state_action(memory, MemoryAction.TRASH, window),
                "danger", 110
            ).pack(side="left", padx=4)
        elif memory.status.value == "ARCHIVED":
            self._make_button(
                actions, "Restore",
                lambda: self._perform_state_action(memory, MemoryAction.RESTORE, window),
                "primary", 85
            ).pack(side="left", padx=4)
            self._make_button(
                actions, "Move to Trash",
                lambda: self._perform_state_action(memory, MemoryAction.TRASH, window),
                "danger", 110
            ).pack(side="left", padx=4)
        elif memory.status.value == "TRASHED":
            self._make_button(
                actions, "Restore",
                lambda: self._perform_state_action(memory, MemoryAction.RESTORE, window),
                "primary", 85
            ).pack(side="left", padx=4)
            self._make_button(
                actions, "Delete Forever",
                lambda: self._permanently_delete(memory, window),
                "danger", 115
            ).pack(side="left", padx=4)

        self._make_button(
            window, "Close", window.destroy, "secondary", 90
        ).pack(pady=(8, 20))

    # ------------------------- Create and edit forms -------------------------

    def _open_create_form(self):
        self._open_memory_form()

    def _open_edit_form(self, memory, details_window=None):
        if details_window and details_window.winfo_exists():
            details_window.destroy()
        self._open_memory_form(memory)

    def _open_memory_form(self, memory=None):
        editing = memory is not None
        window = ctk.CTkToplevel(self)
        window.title("Edit Memory" if editing else "Create New Memory")
        window.geometry("620x700")
        window.minsize(560, 650)
        window.configure(fg_color=COLORS["background"])
        window.transient(self)
        window.grab_set()

        heading = "Edit your memory" if editing else "Capture a new memory"
        subheading = "Update the details below." if editing else "Give this moment a place in your story."
        ctk.CTkLabel(
            window, text=heading, font=("Segoe UI", 23, "bold"),
            text_color=COLORS["text"]
        ).pack(anchor="w", padx=28, pady=(24, 2))
        ctk.CTkLabel(
            window, text=subheading, font=("Segoe UI", 11),
            text_color=COLORS["secondary_text"]
        ).pack(anchor="w", padx=28, pady=(0, 18))

        form = ctk.CTkFrame(
            window, fg_color=COLORS["white"], corner_radius=14,
            border_width=1, border_color=COLORS["border"]
        )
        form.pack(fill="both", expand=True, padx=24, pady=(0, 15))

        def field_label(text):
            ctk.CTkLabel(
                form, text=text, font=("Segoe UI", 11, "bold"),
                text_color=COLORS["text"]
            ).pack(anchor="w", padx=20, pady=(13, 5))

        field_label("Memory Title")
        title_entry = ctk.CTkEntry(
            form, height=38, corner_radius=9,
            placeholder_text="e.g. My first day at university",
            border_color=COLORS["border"], fg_color=COLORS["background"],
            text_color=COLORS["text"]
        )
        title_entry.pack(fill="x", padx=20)
        if editing:
            title_entry.insert(0, memory.title)

        field_label("Description")
        description_box = ctk.CTkTextbox(
            form, height=105, corner_radius=9,
            border_width=1, border_color=COLORS["border"],
            fg_color=COLORS["background"], text_color=COLORS["text"],
            font=("Segoe UI", 11)
        )
        description_box.pack(fill="x", padx=20)
        if editing:
            description_box.insert("1.0", memory.description)

        field_label("Date (YYYY-MM-DD)")
        date_entry = ctk.CTkEntry(
            form, height=38, corner_radius=9,
            placeholder_text="YYYY-MM-DD",
            border_color=COLORS["border"], fg_color=COLORS["background"],
            text_color=COLORS["text"]
        )
        date_entry.pack(fill="x", padx=20)
        date_entry.insert(0, memory.date if editing else datetime.now().strftime("%Y-%m-%d"))

        field_label("Category")
        category_menu = ctk.CTkOptionMenu(
            form, values=[x.name for x in Category], height=36,
            fg_color=COLORS["light_purple"], button_color=COLORS["primary"],
            button_hover_color=COLORS["primary_hover"],
            text_color=COLORS["text"]
        )
        category_menu.pack(fill="x", padx=20)
        category_menu.set(memory.category.value if editing else "PERSONAL")

        field_label("Mood")
        mood_menu = ctk.CTkOptionMenu(
            form, values=[x.name for x in Mood], height=36,
            fg_color=COLORS["light_purple"], button_color=COLORS["primary"],
            button_hover_color=COLORS["primary_hover"],
            text_color=COLORS["text"]
        )
        mood_menu.pack(fill="x", padx=20, pady=(0, 15))
        mood_menu.set(memory.mood.value if editing else "NEUTRAL")

        def save():
            title = title_entry.get().strip()
            description = description_box.get("1.0", "end").strip()
            date_value = date_entry.get().strip()
            category = category_menu.get()
            mood = mood_menu.get()

            if not title:
                messagebox.showwarning("Validation", "Please enter a memory title.", parent=window)
                title_entry.focus()
                return
            if not description:
                messagebox.showwarning("Validation", "Please enter a description.", parent=window)
                description_box.focus()
                return
            if len(title) > 100:
                messagebox.showwarning("Validation", "Title must not exceed 100 characters.", parent=window)
                return
            if len(description) > 500:
                messagebox.showwarning("Validation", "Description must not exceed 500 characters.", parent=window)
                return
            try:
                datetime.strptime(date_value, "%Y-%m-%d")
            except ValueError:
                messagebox.showwarning(
                    "Invalid Date", "Enter a valid date in YYYY-MM-DD format.",
                    parent=window
                )
                date_entry.focus()
                return

            try:
                if editing:
                    self.manager.update(memory.id, "TITLE", title)
                    self.manager.update(memory.id, "DESCRIPTION", description)
                    self.manager.update(memory.id, "DATE", date_value)
                    self.manager.update(memory.id, "CATEGORY", category)
                    self.manager.update(memory.id, "MOOD", mood)
                    message = "Memory updated successfully."
                else:
                    created = self.manager.create(
                        title, description, date_value, category, mood
                    )
                    message = f"Memory {created.id} saved successfully."
            except (ValueError, KeyError) as error:
                messagebox.showerror("Could not save memory", str(error), parent=window)
                return
            except Exception as error:
                messagebox.showerror(
                    "Unexpected Error", f"The memory could not be saved:\n{error}",
                    parent=window
                )
                return

            window.destroy()
            self.refresh()
            messagebox.showinfo("MemoryBox", message, parent=self)

        footer = ctk.CTkFrame(window, fg_color="transparent")
        footer.pack(fill="x", padx=24, pady=(0, 18))
        self._make_button(footer, "Cancel", window.destroy, "secondary", 100).pack(side="right", padx=(8, 0))
        self._make_button(footer, "Save Memory" if not editing else "Save Changes", save, "primary", 140).pack(side="right")

        title_entry.focus()

    # ------------------------- Memory actions -------------------------

    def _toggle_important(self, memory, details_window=None):
        try:
            self.manager.set_important(memory.id, not memory.is_important)
        except Exception as error:
            messagebox.showerror("Action failed", str(error), parent=self)
            return
        if details_window and details_window.winfo_exists():
            details_window.destroy()
        self.refresh()

    def _perform_state_action(self, memory, action, details_window=None):
        labels = {
            MemoryAction.ARCHIVE: "archive this memory",
            MemoryAction.RESTORE: "restore this memory",
            MemoryAction.TRASH: "move this memory to the trash"
        }
        if action == MemoryAction.TRASH:
            if not messagebox.askyesno(
                "Move to Trash", "Are you sure you want to move this memory to the trash?",
                parent=self
            ):
                return
        try:
            self.manager.change_state(memory.id, action)
        except Exception as error:
            messagebox.showerror("Action failed", str(error), parent=self)
            return
        if details_window and details_window.winfo_exists():
            details_window.destroy()
        self.refresh()
        messagebox.showinfo("MemoryBox", f"Memory successfully updated: {labels[action]}.", parent=self)

    def _permanently_delete(self, memory, details_window=None):
        confirmed = messagebox.askyesno(
            "Delete Permanently",
            f"This will permanently delete '{memory.title}'. This action cannot be undone.\n\nContinue?",
            icon="warning", parent=self
        )
        if not confirmed:
            return
        try:
            self.manager.delete_permanently(memory.id)
        except Exception as error:
            messagebox.showerror("Delete failed", str(error), parent=self)
            return
        if details_window and details_window.winfo_exists():
            details_window.destroy()
        self.refresh()
        messagebox.showinfo("MemoryBox", "Memory permanently deleted.", parent=self)

    # ------------------------- Start -------------------------

    def run(self):
        self.mainloop()
