export default function CartItem({ item, onRemove }) {
  return (
    <div className="cart-item">
      <div>
        <h4>{item.photo_title}</h4>
        <p>{item.price} $</p>
      </div>
      <button onClick={() => onRemove(item.photo)}>Удалить</button>
    </div>
  )
}
