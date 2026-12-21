import numpy as np
from collections import Counter


class OrderType:
    # Do not change this enum
    ASC = 0
    DES = 1


class Statistics:
    def __init__(self, bills: list[Bill]):
        # Do not change this method
        self.bills = bills

    def find_top_sell_product(self) -> (Product, int):
        # La manera rápida de hacer todo esto no la sé. Aquí va la lenta:
        appearances_of_products = []
        for b in self.bills:    # Iteramos todas las facturas
            for p in b.products:    # En cada factura, iteramos los productos:
                appearances_of_products.append(p)
        # Con la lista de todo lo vendido, contamos cuantas veces aparece
        # cada uno, y devolvemos el que más veces aparece, y cuántas.
        item_sale_count = Counter(appearances_of_products)
        commonest = item_sale_count.most_common(1)[0][0]
        return (commonest, item_sale_count.get(commonest))

    def find_top_two_sellers(self) -> list:
        # Empezamos haciendo una lista de todos los vendedores en las facturas.
        # Y una lista paralela con sus totales vendidos
        list_sellers = []
        list_totals = []
        for b in self.bills: # Iteramos todas las facturas
            current_seller = b.seller
            current_total = b.calculate_total()
        # Si el vendedor no figura en la lista, lo ponemos y también su total.
            if current_seller not in list_sellers:
                list_sellers.append(current_seller)
                list_totals.append(current_total)
            else: # Si el vendedor ya está en la lista, sumamos a su total.
                index = list_sellers.index(current_seller)
                list_totals[index] += current_total
        # Ahora tenemos a los vendedores y sus respectivos totales.
        # Buscamos el valor máximo y segundo de ventas
        top1_total = max(list_totals)
        top1_seller = list_sellers[list_totals.index(top1_total)]
        list_totals.remove(top1_total)
        list_sellers.remove(top1_seller)
        top2_total = max(list_totals)
        top2_seller = list_sellers[list_totals.index(top2_total)]
        return [top1_seller, top2_seller]

    def find_buyer_lowest_total_purchases(self) -> (Buyer, float):
        # Hacemos lo mismo que antes, solo que con compradores en
        # lugar de vendedores y con mínimo de compras en lugar de máximo.
        list_buyers = []
        list_totals = []
        for b in self.bills: # Iteramos todas las facturas
            current_buyer = b.buyer
            current_total = b.calculate_total()
        # Si el comprador no figura en la lista, lo ponemos y también su total.
            if current_buyer not in list_buyers:
                list_buyers.append(current_buyer)
                list_totals.append(current_total)
            else: # Si el comprador ya está en la lista, sumamos a su total.
                index = list_buyers.index(current_buyer)
                list_totals[index] += current_total
        # Ahora tenemos a los compradores y sus respectivos totales.
        # Buscamos el valor mínimo:
        bot1_total = min(list_totals)
        bot1_buyer = list_buyers[list_totals.index(bot1_total)]
        return [bot1_buyer, bot1_total]

    def order_products_by_tax(self, order_type: OrderType) -> tuple:
        # Hacemos una lista con los productos y una con los impuestos:
        product_list = []
        tax_list = []
        for b in self.bills:
            for p in b.products:
                current_tax = p.calculate_total_taxes()
                if p not in product_list:
                    product_list.append(p)
                    tax_list.append(current_tax)
                else:
                    index = product_list.index(p)
                    tax_list[index] += current_tax
        # Aquí acabamos con ambas listas completas pero separadas.
        # Ahora para componer las tuplas ordenadamente, usaremos
        # un algoritmo ultra ineficiente:
        unsorted_tuples = []
        for i in range(len(product_list)):
            unsorted_tuples.append((product_list[i], tax_list[i]))
        print(unsorted_tuples)
        if order_type == 0:
            sorted_tuples = sorted(unsorted_tuples, key=lambda tup: tup[1])
        elif order_type == 1:
            sorted_tuples = sorted(unsorted_tuples, key=lambda tup: tup[1], reverse = True)
        else:
            pass
        return sorted_tuples

    def show(self):
        # Do not change this method
        print("Bills")
        for bill in self.bills:
            bill.print()
