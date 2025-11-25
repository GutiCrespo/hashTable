class HashTable:
    
    def __init__(self, data, size):
        self.size = size
        self.buckets = [[] for _ in range(self.size)]
        self.collisions = 0
    
        # Criamos a HashTable utilizando o próprio insert
        for item in data:
            # Passamos ("item", "item"), pq estamos utilizando par key/value, mas como "nomes" não possuem value, iremos passar o próprio item como este valor
            self.insert(item, item)

    # Função hash:
    def _hash(self, key):
        hash_value = 0
        multiplier_base = 19 # Este multiplifcador, serve basicamente para aumentar a dispersão do hash final, fazendo com que números parecidos, tenham um hash diferente
        
        # Criamos um "hash_value" novo para cada letra, sempre utilizando como base para a criação do hash, o % size para garantir que seja um valor possível.
        for char in key:
            hash_value = (hash_value * multiplier_base + ord(char)) % self.size
            
        return hash_value

    def insert(self, key, value):
        index = self._hash(key)
        linked_list = self.buckets[index]

        # Contabilizamos colisões se a linked_list for vazia (ou seja, será a primeira inserção) AND não estamos apenas atualizando um valor (ou seja, verifica se já tem alguém com a mesma chave na lista)
        if len(linked_list) > 0 and not any(k == key for k, _ in linked_list):
            self.collisions += 1

        # Se "key" já existe na lista, atualizamos seu "value"
        for i, (k, v) in enumerate(linked_list):
            if k == key:
                linked_list[i] = (key, value)
                return
        
        # Outros casos: inserimos à lista naquele bucket selecionado no início da função
        linked_list.append((key, value))

        print(f"'{key}' → index {index}")

    def show_buckets(self):
        print("\n--- HASH TABLE (with linked lists) ---")
        for i, linked_list in enumerate(self.buckets):
            if linked_list:
                names = ", ".join([item[0] for item in linked_list])
                print(f"{i:2d} → {names}")
        print("-------------------------------------------")

    def summary(self):
        print("\n--- FINAL ANALYSIS ---")
        print(f"table size: {self.size}")
        print(f"number of items: {sum(len(b) for b in self.buckets)}")
        print(f"total collisions: {self.collisions}")
        print("-------------------------------------------")

# Lista gerada no ChatGPT, respeitando a solicitação de nomes reais, com acentos, semelhantes, etc...
names = [
    "Ana", 
    "Ana", 
    "Ana Clara",
    "Ana-Clara",
    "João",
    "Joao",
    "João Pedro",
    "José",
    "José",
    "Maria",
    "Maria Clara",
    "Maria-Clara",
    "María",   
    "Marina",
    "Mariana",
    "Mariane",
    "Mariane",  
    "Luís",
    "Luis",
    "Luiz",
    "Luiz Felipe",
    "Felipe",
    "Phillipe",
    "Filipe",
    "Guilherme",
    "Guilhermme",  
    "Érica",
    "Erica",
    "Érik",
    "Erick"
]

hash_table = HashTable(names, size=10)
hash_table.show_buckets()
hash_table.summary()
