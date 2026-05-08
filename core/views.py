from django.shortcuts import render
from django.shortcuts import get_object_or_404
from .models import Produto
from django.http import HttpResponse
from django.template import loader

def index(request):
    # print(dir(request))
    # print(f" 方法: {request.headers}")
    # print(f" User Agent: {request.headers['User-Agent']}")
    # print(f" 用户: {request.user} 姓氏: {request.user.last_name} 邮箱: {request.user.email}")
    # if str(request.user) == 'AnonymousUser':
    #     teste = '用户未登录。'
    # else:
    #    teste = '用户已登录。'
    produtos = Produto.objects.all()

    context = {'curso': 'Zachary 标注数据管理与展示系统',
               'outro': '系统本地运行完全正常，服务已就绪！',
               'produtos': produtos}
    return render(request, 'index.html', context)


def contato(request):
    return render(request, 'contato.html')


def produto(request, pk):
    # prod = Produto.objects.get(id=pk)
    prod = get_object_or_404(Produto, id=pk)
    context = {'prod': prod}
    return render(request, 'produto.html', context)

def error404(request, exception):
    template = loader.get_template('404.html')
    return HttpResponse(content=template.render(), content_type='text/html; charset=utf8', status=404)


def error500(request):
    template = loader.get_template('500.html')
    return HttpResponse(content=template.render(), content_type='text/html; charset=utf8', status=500)