# Tenant (Müşteri) Yönetim Rehberi

Bu rehber, bir sistem yöneticisinin mevcut `django-tenants` mimarisinde tenant'ları (müşterileri) nasıl yöneteceğini açıklamaktadır.

## 1. Public Schema (Ortak Şema) Kurulumu

Müşteri tenant'ları oluşturulmadan önce, sistem merkezi yönlendirme ve paylaşılan verileri işlemek için bir "public" (ortak) şemaya ihtiyaç duyar. Uygulamayı ilk kez çalıştırıyorsanız, public tenant'ı ve ana domain'i (alan adını) oluşturmalısınız.

Django shell'i açın:
```bash
python manage.py shell
```

Ardından public tenant'ı oluşturmak için aşağıdaki Python kodunu çalıştırın:
```python
from library_saas.models import Client, Domain

# public tenant'ı oluşturun
tenant = Client(schema_name='public',
                name='Shinera Public Library',
                paid_until='2099-12-31',
                on_trial=False)
tenant.save()

# Tenant için bir veya daha fazla alan adı (domain) ekleyin
domain = Domain()
domain.domain = 'shinera.duckdns.org' # buraya port veya www eklemeyin! yerel sunucuda 'localhost' kullanabilirsiniz.
domain.tenant = tenant
domain.is_primary = True
domain.save()
```

## 2. Yeni Bir Tenant (Müşteri) Oluşturma

Bir müşteri için yeni bir tenant (SaaS istemcisi) oluşturmak üzere yine Django shell'i kullanabilirsiniz.

Django shell'i açın:
```bash
python manage.py shell
```

`customer1` ve alan adını müşteriye ait spesifik detaylarla değiştirerek aşağıdaki Python kodunu çalıştırın:
```python
from library_saas.models import Client, Domain

# ilk gerçek tenant'ınızı (müşterinizi) oluşturun
tenant = Client(schema_name='customer1',
                name='Customer 1 Library',
                paid_until='2027-12-31',
                on_trial=True)
tenant.save() # migrate_schemas otomatik olarak çalıştırılır, tenant artık hazır!

# Tenant için alan adını (domain) ekleyin
domain = Domain()
domain.domain = 'customer1.shinera.duckdns.org' # buraya port veya www eklemeyin!
domain.tenant = tenant
domain.is_primary = True
domain.save()
```

## 3. Tenant Yöneticisi (Admin) Oluşturma

Her tenant izole bir sistem gibi davranır, bu da kullanıcıların ve yetkili (superuser) hesapların sadece bulundukları şemaya ait oldukları anlamına gelir. Yeni oluşturulan bir tenant için bir admin (superuser) oluşturmak istiyorsanız `tenant_command` komutunu kullanmalısınız.

Terminalinizde aşağıdaki komutu çalıştırın:
```bash
python manage.py tenant_command createsuperuser --schema=customer1
```
Terminaldeki yönlendirmeleri izleyerek tenant yöneticisi için kullanıcı adı, e-posta ve şifreyi belirleyin.

## 4. Tenant'a (Müşteriye) Erişim

`django-tenants` mimarisi, gelen istekler için hangi şemanın sorgulanacağını belirlemek amacıyla alt alan adlarına (subdomain) dayalı bir yönlendirme kullanır.

Bir müşteri `http://customer1.shinera.duckdns.org` adresine girdiğinde, uygulama otomatik olarak şunları yapar:
1. Gelen hostname'i (`customer1.shinera.duckdns.org`) inceler.
2. Bu hostname'i (`public` şemasında bulunan) `Domain` tablosunda arar.
3. İlgili tenant'ı bulur (`customer1`).
4. PostgreSQL'in `search_path` (arama yolu) ayarını `customer1` şeması olarak değiştirir.

Böylece müşteri, sadece kendine ait kütüphane verilerine erişebilir ve özel tenant yöneticisi (admin) kimlik bilgileriyle `http://customer1.shinera.duckdns.org/admin/` üzerinden kendi yönetim paneline giriş yapabilir.

