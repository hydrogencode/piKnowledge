title: Enforce required methods with abstract base classes
keywords: python abc modulu, abstract base class kullanimi, zorunlu metot tanimlama
1. Import ABC and abstractmethod from the abc module.
2. Define a base class inheriting from ABC with methods marked @abstractmethod.
3. Any subclass that doesn't implement all abstract methods can't be instantiated.
4. Use this pattern to enforce a consistent interface across several related classes.
Pitfalls: forgetting to actually inherit from ABC means the abstractmethod decorator has no enforcing effect at all.
