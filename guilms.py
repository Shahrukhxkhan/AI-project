import tkinter as tk
from tkinter import messagebox, font as tkfont

# ==========================================
# LIBRARY DATA
# ==========================================

library = []
library_graph = {}

# ==========================================
# THEME COLORS
# ==========================================

BG_DARK       = "#0f1117"
BG_CARD       = "#1a1d27"
BG_INPUT      = "#22263a"
ACCENT_BLUE   = "#4f8ef7"
ACCENT_PURPLE = "#a259f7"
ACCENT_GREEN  = "#3dd68c"
ACCENT_RED    = "#f7615f"
ACCENT_ORANGE = "#f7a459"
ACCENT_CYAN   = "#3dd6d6"
TEXT_PRIMARY  = "#e8eaf6"
TEXT_MUTED    = "#8892b0"
BORDER_COLOR  = "#2e3250"

# ==========================================
# BASIC FUNCTIONS
# ==========================================

def add_book():
    book = entry_book.get().strip()
    if book == "":
        messagebox.showerror("Error", "Enter a book title.")
        return
    if book not in library:
        library.append(book)
        library_graph[book] = []
        show_toast(f'✅  "{book}" added successfully.')
    else:
        messagebox.showwarning("Warning", "Book already exists.")
    entry_book.delete(0, tk.END)


def add_multiple_books():
    books = entry_book.get().split(",")
    added = []
    for book in books:
        book = book.strip()
        if book and book not in library:
            library.append(book)
            library_graph[book] = []
            added.append(book)
    show_toast(f"✅  Added: {', '.join(added) if added else 'None (duplicates skipped)'}")
    entry_book.delete(0, tk.END)


def remove_book():
    book = entry_book.get().strip()
    if book in library:
        library.remove(book)
        library_graph.pop(book, None)
        show_toast(f'🗑️  "{book}" removed.')
    else:
        messagebox.showerror("Error", "Book not found.")
    entry_book.delete(0, tk.END)


def is_book_available():
    book = entry_book.get().strip()
    if book in library:
        show_toast(f'📗  "{book}" is AVAILABLE.')
    else:
        show_toast(f'📕  "{book}" is NOT available.', color=ACCENT_RED)


def count_books_recursive(book_list):
    if not book_list:
        return 0
    return 1 + count_books_recursive(book_list[1:])


def show_count():
    total = count_books_recursive(library)
    show_toast(f"📚  Total books in library: {total}")


def calculate_fine():
    try:
        days = int(entry_days.get())
        rate_text = entry_rate.get().strip()
        rate = 5 if rate_text == "" else int(rate_text)
        fine = days * rate
        show_toast(f"💰  Total fine: {fine} units", color=ACCENT_ORANGE)
    except Exception:
        messagebox.showerror("Error", "Invalid input for days / rate.")


def sort_books():
    library.sort()
    show_toast(f"🔤  Library sorted. {len(library)} book(s).")


# ==========================================
# GRAPH FUNCTIONS
# ==========================================

def add_relationship():
    book1 = entry_book.get().strip()
    book2 = entry_related.get().strip()
    if book1 in library_graph and book2 in library_graph:
        library_graph[book1].append(book2)
        show_toast(f'🔗  Linked "{book1}" → "{book2}"')
    else:
        messagebox.showerror("Error", "Both books must exist in the library.")


def dfs_library(graph, start_book, visited=None):
    if visited is None:
        visited = set()
    visited.add(start_book)
    result.append(start_book)
    for neighbor in graph[start_book]:
        if neighbor not in visited:
            dfs_library(graph, neighbor, visited)


def start_dfs():
    start_book = entry_book.get().strip()
    if start_book in library_graph:
        global result
        result = []
        dfs_library(library_graph, start_book)
        show_toast("🌐  DFS: " + " → ".join(result), color=ACCENT_CYAN)
    else:
        messagebox.showerror("Error", "Book not found in graph.")


# ==========================================
# TOAST NOTIFICATION (in-window status bar)
# ==========================================

def show_toast(msg, color=ACCENT_GREEN):
    toast_label.config(text=msg, fg=color)
    root.after(4000, lambda: toast_label.config(text=""))


# ==========================================
# FANCY BUTTON FACTORY
# ==========================================

def make_button(parent, text, command, color, col, row):
    btn = tk.Label(
        parent,
        text=text,
        bg=BG_CARD,
        fg=color,
        font=("Segoe UI", 10, "bold"),
        padx=14,
        pady=9,
        cursor="hand2",
        relief="flat",
        bd=0,
    )
    btn.grid(row=row, column=col, padx=6, pady=5, sticky="ew")

    # Hover effects
    btn.bind("<Enter>", lambda e, b=btn, c=color: b.config(bg=c, fg=BG_DARK))
    btn.bind("<Leave>", lambda e, b=btn, c=color: b.config(bg=BG_CARD, fg=c))
    btn.bind("<Button-1>", lambda e: command())
    return btn


def make_entry(parent, placeholder):
    frame = tk.Frame(parent, bg=BORDER_COLOR, padx=1, pady=1)
    e = tk.Entry(
        frame,
        width=38,
        bg=BG_INPUT,
        fg=TEXT_PRIMARY,
        insertbackground=ACCENT_BLUE,
        relief="flat",
        font=("Segoe UI", 11),
        bd=6,
    )
    e.insert(0, placeholder)
    e.config(fg=TEXT_MUTED)

    def on_focus_in(event):
        if e.get() == placeholder:
            e.delete(0, tk.END)
            e.config(fg=TEXT_PRIMARY)

    def on_focus_out(event):
        if e.get() == "":
            e.insert(0, placeholder)
            e.config(fg=TEXT_MUTED)

    e.bind("<FocusIn>", on_focus_in)
    e.bind("<FocusOut>", on_focus_out)
    e.pack()
    frame.pack(pady=4)
    return e


# ==========================================
# GUI WINDOW
# ==========================================

root = tk.Tk()
root.title("📚 Library Management System")
root.geometry("660x720")
root.configure(bg=BG_DARK)
root.resizable(False, False)

# ── Header ──────────────────────────────────────────────────────────────────
header = tk.Frame(root, bg=BG_DARK, pady=18)
header.pack(fill="x")

tk.Label(
    header,
    text="📚  Library Management System",
    bg=BG_DARK,
    fg=TEXT_PRIMARY,
    font=("Segoe UI", 20, "bold"),
).pack()
tk.Label(
    header,
    text="Manage your books with modern elegance",
    bg=BG_DARK,
    fg=TEXT_MUTED,
    font=("Segoe UI", 10),
).pack()

# Divider
tk.Frame(root, bg=BORDER_COLOR, height=1).pack(fill="x", padx=24)

# ── Input Card ───────────────────────────────────────────────────────────────
input_card = tk.Frame(root, bg=BG_CARD, bd=0, pady=16, padx=24)
input_card.pack(fill="x", padx=24, pady=(18, 6))

tk.Label(input_card, text="BOOK TITLE", bg=BG_CARD, fg=TEXT_MUTED,
         font=("Segoe UI", 8, "bold")).pack(anchor="w")
entry_book = make_entry(input_card, "e.g. The Great Gatsby")

tk.Label(input_card, text="RELATED BOOK  (for graph)", bg=BG_CARD, fg=TEXT_MUTED,
         font=("Segoe UI", 8, "bold")).pack(anchor="w", pady=(8, 0))
entry_related = make_entry(input_card, "e.g. To Kill a Mockingbird")

fine_row = tk.Frame(input_card, bg=BG_CARD)
fine_row.pack(fill="x", pady=(8, 0))

fine_left = tk.Frame(fine_row, bg=BG_CARD)
fine_left.pack(side="left", expand=True, fill="x")
tk.Label(fine_left, text="DAYS LATE", bg=BG_CARD, fg=TEXT_MUTED,
         font=("Segoe UI", 8, "bold")).pack(anchor="w")
entry_days = tk.Entry(fine_left, width=14, bg=BG_INPUT, fg=TEXT_PRIMARY,
                      insertbackground=ACCENT_BLUE, relief="flat",
                      font=("Segoe UI", 11), bd=6)
entry_days.pack(anchor="w")

fine_right = tk.Frame(fine_row, bg=BG_CARD)
fine_right.pack(side="left", expand=True, fill="x", padx=(12, 0))
tk.Label(fine_right, text="RATE / DAY (default 5)", bg=BG_CARD, fg=TEXT_MUTED,
         font=("Segoe UI", 8, "bold")).pack(anchor="w")
entry_rate = tk.Entry(fine_right, width=14, bg=BG_INPUT, fg=TEXT_PRIMARY,
                      insertbackground=ACCENT_BLUE, relief="flat",
                      font=("Segoe UI", 11), bd=6)
entry_rate.pack(anchor="w")

# ── Action Buttons ────────────────────────────────────────────────────────────
btn_card = tk.Frame(root, bg=BG_CARD, bd=0, pady=14, padx=24)
btn_card.pack(fill="x", padx=24, pady=6)

tk.Label(btn_card, text="ACTIONS", bg=BG_CARD, fg=TEXT_MUTED,
         font=("Segoe UI", 8, "bold")).grid(row=0, column=0, columnspan=3,
                                             sticky="w", pady=(0, 6))

btn_card.columnconfigure(0, weight=1)
btn_card.columnconfigure(1, weight=1)
btn_card.columnconfigure(2, weight=1)

make_button(btn_card, "➕  Add Book",          add_book,           ACCENT_GREEN,  0, 1)
make_button(btn_card, "📋  Add Multiple",       add_multiple_books, ACCENT_BLUE,   1, 1)
make_button(btn_card, "🗑️  Remove Book",        remove_book,        ACCENT_RED,    2, 1)
make_button(btn_card, "🔍  Check Availability", is_book_available,  ACCENT_CYAN,   0, 2)
make_button(btn_card, "🔢  Count Books",        show_count,         ACCENT_PURPLE, 1, 2)
make_button(btn_card, "🔤  Sort Books",         sort_books,         ACCENT_BLUE,   2, 2)
make_button(btn_card, "💰  Calculate Fine",     calculate_fine,     ACCENT_ORANGE, 0, 3)
make_button(btn_card, "🔗  Add Relationship",   add_relationship,   ACCENT_PURPLE, 1, 3)
make_button(btn_card, "🌐  DFS Traversal",      start_dfs,          ACCENT_CYAN,   2, 3)

# ── Exit button ───────────────────────────────────────────────────────────────
exit_frame = tk.Frame(root, bg=BG_DARK)
exit_frame.pack(pady=(6, 2))
exit_btn = tk.Label(
    exit_frame, text="✕  Exit", bg=BG_DARK, fg=ACCENT_RED,
    font=("Segoe UI", 10, "bold"), cursor="hand2", padx=18, pady=8,
)
exit_btn.pack()
exit_btn.bind("<Button-1>", lambda e: root.quit())
exit_btn.bind("<Enter>", lambda e: exit_btn.config(fg="#ff9999"))
exit_btn.bind("<Leave>", lambda e: exit_btn.config(fg=ACCENT_RED))

# ── Toast / Status Bar ────────────────────────────────────────────────────────
tk.Frame(root, bg=BORDER_COLOR, height=1).pack(fill="x", padx=24, pady=(8, 0))
toast_label = tk.Label(
    root, text="", bg=BG_DARK, fg=ACCENT_GREEN,
    font=("Segoe UI", 10, "bold"), pady=10,
)
toast_label.pack()

# ── Footer ─────────────────────────────────────────────────────────────────────
tk.Label(
    root, text="Library Management System  •  v2.0",
    bg=BG_DARK, fg=BORDER_COLOR, font=("Segoe UI", 8),
).pack(side="bottom", pady=6)

root.mainloop()