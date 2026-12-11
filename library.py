# نعمل قائمة فارغة 
library = []
wishlist = []
# نطلب من المستخدم ان يدخل الكتب الموجوده عنده
book_name = input("Enter the name of a book you own: ")
# نضيف الكتاب الي القائمة
library.append(book_name)
# نطلب من المستخدم ان يدخل الكتاب او يضغظ Enter
book_name = input("Enter the name of another book you own (or press 'Enter' to skip ):") 
# التحقق هل تريد اضافة كتاب اخر ام لا 
if book_name :
    library.append(book_name)
print(f"\nYour Library: ",library)

book_name = input("Enter the name of a book you wish to have in the future: ")
wishlist.append(book_name)
book_name = input("Enter the name of another book you wish to have (or press 'Enter' to skip ):") 

if book_name :
    wishlist.append(book_name)
print(f"\nYour Wishlist: {wishlist}\n")

# نطلب من المستخدم ان يدخل هل في كتاب حصل علية من المستقبل 
acquired_book = input("Enter the name of a book from your wishlist that you've acquired (or press 'Enter' to skip )")
# لو فيه كتاب حصل علية
if acquired_book in wishlist:
# هنضيف الكتاب الي قائمة الكتب الخاصة بي
    library.append(acquired_book)
# نحذف الكتاب من قائمة التمنيات
    wishlist.remove(acquired_book)

print(f"\nUpdated Library: {library}")
print(f"Updated Wishlist: {wishlist}\n")

# فية كتاب عايز تتبرع بي
donate_book = input("Enter the name of a book from your library you wish to donate (or press 'Enter' to skip )")
# لو فية كتاب اتبرع بي
if donate_book in library:
# هانحظف الكتاب من القائمة الخاصة بي
    library.remove(donate_book)
print(f"\nFinal Library after Donations: {library}")


