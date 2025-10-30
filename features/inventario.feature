Feature: Gestión de productos en inventario

  Scenario: Crear un nuevo producto
    Given la API está activa
    When creo un producto con nombre "Laptop", precio 2000 y stock 5
    Then la respuesta debe tener código 201

  Scenario: Listar productos existentes
    Given la API está activa
    When solicito la lista de productos
    Then debo recibir una lista en formato JSON
