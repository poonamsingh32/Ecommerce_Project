from django.urls import path
from .import views


urlpatterns=[
    #urlNAme/action  functionName   anchor tag
    path('',views.adminlogin),  # first page is always default page
    path('dashboard',views.dashboard,name='dashboard'),
    path('showcategories',views.showCategories,name='showCategories'),
    path('loadCategory',views.loadCategory,name='loadCategory'),
    path('adminLogin',views.login,name='adminLogin'),
    path('logout',views.logout,name='logout'),
    path('',views.loadCategory),
    path('insert_category',views.insertRecord),
    #passing parameter in the url
    path('get/<int:cid>',views.getRecordById,name='edit'),
    path('update/<int:cid>',views.updateRecord),
    path('delete/<int:cid>',views.deleteRecord,name='delete_category'),
                      #subcategories Start Here
    path('showsubcategories',views.showsubcategories,name='showsubcategories'),
    path('add_subcategory/',views.add_subcategory,name='add_subcategory'),
    path('insertsubcategory',views.insertRecord_subcate,name='insertsubcategory'),
    path('edit_subcategory/<int:cid>/', views.editRecordById, name='edit_subcategory'),
    path('updatesubcat/<int:subcat_id>/', views.updateSubCategory, name='update_subcategory'),




]